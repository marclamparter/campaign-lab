// Proof: start /campaign-lab via the Claude Agent SDK, relay AskUserQuestion to the terminal,
// send the typed answer back, stop at the first question after "Setup 1/4".
// Usage: node proof.mjs <path-to-a-COPY-of-campaign-lab>
import { query } from '@anthropic-ai/claude-agent-sdk';
import readline from 'node:readline';

const cwd = process.argv[2];
if (!cwd || cwd.endsWith('Desktop/campaign-lab')) throw new Error('Pass a throwaway copy of the lab, never the real folder.');
const lines = readline.createInterface({ input: process.stdin })[Symbol.asyncIterator]();
const ask = async (p) => { process.stdout.write(p); return ((await lines.next()).value ?? '').trim(); };

let setupDone = false; // true once a "Setup 1/4" screen was answered
const abort = new AbortController();

function stop(why) { if (abort.signal.aborted) return; console.log(`\n■ Stopping: ${why}`); abort.abort(); }

async function canUseTool(tool, input) {
  if (tool !== 'AskUserQuestion') return { behavior: 'allow', updatedInput: input };
  if (setupDone) {
    printQuestions(input.questions);
    stop('next question reached after Setup 1/4');
    return { behavior: 'deny', message: 'Proof finished.', interrupt: true };
  }
  const answers = {};
  for (const q of input.questions) {
    printQuestions([q]);
    const raw = await ask(q.multiSelect ? '> numbers (comma) or text: ' : '> number or text: ');
    const picks = raw.split(',').map((s) => q.options[Number(s.trim()) - 1]?.label);
    answers[q.question] = picks.every(Boolean) && raw ? picks.join(', ') : raw; // else free text = "Other"
    console.log(`  → sent: ${answers[q.question]}`);
  }
  if (input.questions.some((q) => q.question.startsWith('Setup 1/4'))) setupDone = true;
  return { behavior: 'allow', updatedInput: { ...input, answers } };
}

function printQuestions(qs) {
  for (const q of qs) {
    console.log(`\n? [${q.header}] ${q.question}${q.multiSelect ? ' (multi)' : ''}`);
    q.options.forEach((o, i) => console.log(`  ${i + 1}. ${o.label} — ${o.description}`));
    console.log('  (or type your own answer = Other)');
  }
}

try {
  for await (const msg of query({
    prompt: '/campaign-lab',
    options: {
      cwd,
      settingSources: ['project'], // loads CLAUDE.md, .claude/skills, .claude/agents
      // No tool blocking: the skill refuses to start when it sees writes or commands blocked.
      // Safety comes from cwd being a throwaway copy of the lab (see run.sh).
      canUseTool,
      abortController: abort,
    },
  })) {
    if (msg.type === 'assistant') {
      for (const b of msg.message.content) if (b.type === 'text' && b.text.trim()) console.log(`\nClaude: ${b.text.trim()}`);
    }
    if (msg.type === 'result') { stop(setupDone ? 'Claude asked in chat after Setup 1/4' : `turn ended (${msg.subtype})`); break; }
  }
} catch (e) {
  if (!abort.signal.aborted) throw e;
}
process.exit(0);
