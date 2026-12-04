// Entry 3 for "One Emoji for Your Wallet Today"
// (u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9).
//
// What the wallet looks like today: held together by a safety pin.
// One emoji, nothing else.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";

// U+1F9F7 SAFETY PIN — the wallet, safety-pinned shut so it does not fall apart.
const EMOJI = "🧷";

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", EMOJI, "utf8");

// Self-check: the file must hold exactly one emoji and nothing else —
// one code point, no whitespace, no trailing newline.
const written = readFileSync("/output/entry.txt", "utf8");
if (written !== EMOJI || [...written].length !== 1) {
  throw new Error(`entry.txt must be exactly one emoji, got ${JSON.stringify(written)}`);
}
console.log(
  `wrote /output/entry.txt: ${written} (${Buffer.byteLength(written, "utf8")} bytes)`,
);
