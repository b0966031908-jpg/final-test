const CONFIG = {
  tones: ["正式", "親切", "簡潔", "熱情", "謙虛", "自信"],
  minLength: 50,
  maxLength: 800,
  suggestionCount: 3,
  longRatio: 1.5,
};

const textEl = document.getElementById("text-input");
const toneEl = document.getElementById("tone-select");
const btnEl = document.getElementById("submit-btn");
const statusEl = document.getElementById("status-msg");
const rewrittenEl = document.getElementById("rewritten-out");
const suggestionsEl = document.getElementById("suggestions-out");

CONFIG.tones.forEach((tone) => {
  const opt = document.createElement("option");
  opt.value = tone;
  opt.textContent = tone;
  toneEl.appendChild(opt);
});

function countChars(text) {
  return (text || "").replace(/\s+/g, "").length;
}

function fakeAsk(text, tone) {
  return [
    "改寫：（假 AI 示範，語氣：" + tone + "）",
    text,
    "建議：開頭可先點出申請動機與核心亮點。",
    "建議：補充具體專案或實習成果佐證能力。",
    "建議：結尾呼應未來目標與貢獻。",
  ].join("\n");
}

function parseReply(reply) {
  const mark = "改寫：";
  const idx = (reply || "").indexOf(mark);
  if (idx === -1) return null;
  const body = reply.slice(idx + mark.length);
  const rewrittenLines = [];
  const suggestions = [];

  for (const line of body.split(/\r?\n/)) {
    const clean = line.trim();
    if (clean.startsWith("建議：")) {
      const content = clean.slice(3).trim();
      if (content) suggestions.push(content);
    } else if (suggestions.length === 0) {
      rewrittenLines.push(line);
    }
  }
  const rewritten = rewrittenLines.join("\n").trim();
  if (!rewritten) return null;
  return { rewritten, suggestions: suggestions.slice(0, CONFIG.suggestionCount) };
}

btnEl.addEventListener("click", () => {
  const raw = (textEl.value || "").trim();
  const origCount = countChars(raw);
  const tone = toneEl.value;

  rewrittenEl.value = "";
  suggestionsEl.value = "";

  if (origCount === 0) return (statusEl.textContent = "請先貼上自傳內容。");
  if (origCount < CONFIG.minLength) return (statusEl.textContent = "內容太短，請至少寫 " + CONFIG.minLength + " 字。");
  if (origCount > CONFIG.maxLength) return (statusEl.textContent = "內容太長，請在 " + CONFIG.maxLength + " 字以內。");
  if (!CONFIG.tones.includes(tone)) return (statusEl.textContent = "請選擇語氣。");

  const parsed = parseReply(fakeAsk(raw, tone));
  if (!parsed) return (statusEl.textContent = "AI 回覆格式不正確，請再試一次。");

  const newCount = countChars(parsed.rewritten);
  let msg = "改寫完成，共 " + newCount + " 字。";
  if (newCount > origCount * CONFIG.longRatio) {
    msg += "改寫後比原文長很多，請確認內容。";
  }
  statusEl.textContent = msg;
  rewrittenEl.value = parsed.rewritten;
  suggestionsEl.value = parsed.suggestions.map((s, i) => (i + 1) + ". " + s).join("\n");
});