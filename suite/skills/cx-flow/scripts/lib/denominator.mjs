// Denominator rule (S2): a claim about how many people did or said something carries its base, "4 / 12 katılımcı".
// From the Anthropic knowledge-work-plugins design question list (Apache-2.0; the rule only, no text taken).
// Flags a bare count ("4 katılımcı", "3 users") and a vague share ("çoğu katılımcı", "most participants").
// Accepted: "4 / 12 katılımcı", "4/12 participants", "12 katılımcının 4'ü", "5 kişiden 4'ü", "n = 12", a percentage
// with its base ("%33 (4 / 12)"), a sample ("5 kullanıcıyla test", "5 kullanıcı testi", "Ağaç testi (30 katılımcı)"),
// a threshold ("30 katılımcının altı") and a corpus ("412 kullanıcı yorumu").
// Code blocks, HTML comments and table separator rows are ignored.

const WHO = '(?:katılımcı|görüşmeci|yanıtlayan|kullanıcı|participant|respondent|interviewee|user)';
const END = '(?![\\p{L}\\p{N}])';
// "5 kullanıcıyla test" names a sample (it is the base), so the comitative suffixes are not flagged.
// "5 kullanıcı testi" and "30 katılımcının altı" name a planned sample or a threshold, not a finding.
const BARE = new RegExp(`(^|[^\\d/.,])(\\d+)\\s+${WHO}(?:s|lar|ler|ı|i|nın|nin|ya|ye|dan|den|ndan|nden)?${END}(?!\\s+(?:yorum|şikâyet|şikayet|değerlendirme|review|comment|complaint|(?:test|testi|testleri|görüşme|görüşmesi|görüşmeleri|mülakat|mülakatı|oturum|oturumu|interviews?|sessions?|altı|altında|üstü|üzerinde|or more|or fewer)${END}))`, 'giu');
const VAGUE = new RegExp(`(?<![\\p{L}])(çoğu|birçok|pek çok|çoğunluk|neredeyse tüm|hemen hemen tüm|most|many|majority of|almost all)\\s+(?:of the\\s+)?${WHO}`, 'giu');
// A planned sample ("Concierge test, 5 kullanıcı", "en az 30 katılımcı") is the base itself, not a finding.
const SAMPLE = /(test|görüşme|mülakat|örneklem|en az|en fazla|toplam|sample|interview|at least|recruit|total)\P{L}*$/iu;
// "Ağaç testi G1–G8 (30 katılımcı)": a method named in the same clause with the count in parentheses after it.
const PLANNED = /(test|görüşme|mülakat|anket|örneklem|çalışma|sample|interview|survey|study)\p{L}*[^.;:|()]{0,40}\($/iu;
const BASED = /\d+\s*\/\s*\d+|\bn\s*=\s*\d+|\d+\s+\p{L}*(?:dan|den|nın|nin|ın|in)\s+\d+/iu;

/** Lines that state a count of people without a base: [{ line, text, message }]. */
export function denominatorIssues(md) {
  const out = [];
  const body = String(md).replace(/```[\s\S]*?```/g, m => m.replace(/[^\n]/g, '')).replace(/<!--[\s\S]*?-->/g, m => m.replace(/[^\n]/g, ''));
  body.split('\n').forEach((line, i) => {
    if (/^\s*\|[\s|:-]*\|\s*$/.test(line)) return;
    for (const m of line.matchAll(BARE)) {
      const near = line.slice(Math.max(0, m.index - 12), m.index + m[0].length + 24);
      const before = line.slice(0, m.index + m[1].length);
      if (BASED.test(near) || SAMPLE.test(before.slice(-24)) || PLANNED.test(before.slice(-60))) continue;
      out.push({ line: i + 1, text: m[0].trim(), message: `"${m[0].trim()}" has no base: write "${m[2]} / N …"` });
    }
    for (const m of line.matchAll(VAGUE)) {
      if (BASED.test(line)) continue;
      out.push({ line: i + 1, text: m[0], message: `"${m[0]}" is a share without numbers: write "X / N …"` });
    }
  });
  return out;
}
