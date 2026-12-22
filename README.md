# Thai Bank Deposit Optimizer

Agent Skill สำหรับเปรียบเทียบเงินฝากเฉพาะธนาคารพาณิชย์ที่จดทะเบียนและได้รับใบอนุญาตในประเทศไทย โดยเน้นการคุ้มครองเงินต้น สภาพคล่อง และผลตอบแทนสุทธิหลังภาษี

[ภาษาไทย](#ภาษาไทย) · [English](#english)

## ภาษาไทย

### ขอบเขตธนาคาร

- ครอบคลุมธนาคารพาณิชย์ที่จดทะเบียนในไทย รวมธนาคารไทยที่มีผู้ถือหุ้นต่างชาติและธนาคารพาณิชย์ไร้สาขาที่ได้รับใบอนุญาตในไทย
- ข้อมูลอ้างอิง ณ 22 ธันวาคม 2569: 17 ธนาคารพาณิชย์แบบมีสาขา และ 1 ธนาคารไร้สาขา (18 แห่ง) โดยตรวจรายชื่อกับ ธปท. และ สคฝ. ใหม่ทุกครั้ง และระบุธนาคารที่ยังไม่มีผลิตภัณฑ์หรือยังตรวจสอบไม่ได้
- ไม่รวมสาขาธนาคารต่างประเทศ ธนาคารเฉพาะกิจของรัฐ เช่น ออมสิน ธ.ก.ส. ธอส. สหกรณ์ และผู้ให้บริการที่ไม่ใช่ธนาคารพาณิชย์ไทย

### ทำอะไรได้บ้าง

- ค้นหาอัตราดอกเบี้ยและโปรโมชั่นล่าสุดจาก ธปท. เว็บไซต์ธนาคาร และประกาศผลิตภัณฑ์
- เปรียบเทียบเงินฝากออมทรัพย์ เงินฝากประจำระยะสั้น/กลาง/ยาว เงินฝากดิจิทัล และเงินฝากปลอดภาษีรายเดือน
- ตรวจสอบเงินฝากขั้นต่ำ เพดานดอกเบี้ย คุณสมบัติผู้ฝาก การถอนก่อนกำหนด ค่าธรรมเนียม และวันหมดเขต
- คำนวณดอกเบี้ยตามยอดเงินจริง รวมขั้นบันไดและภาษี ไม่ใช้ตัวเลขสูงสุดบนโฆษณาแทนทั้งยอดฝาก
- คัดกรองตามหลักเกณฑ์คุ้มครองเงินฝาก แล้วเปรียบเทียบผลตอบแทนสุทธิในระยะเวลาเดียวกัน
- เสนอแผนกระจายเงินตามเงื่อนไขที่ผู้ใช้ให้ พร้อมแหล่งอ้างอิงและข้อจำกัด

### ติดตั้งสำหรับ Codex

ต้องมี Git และ Codex ที่รองรับ Agent Skills; Python 3 เป็นทางเลือกสำหรับใช้เครื่องมือคำนวณ ไม่ต้องตั้งค่า API key เพิ่มใน Skill นี้

**Windows (PowerShell)**

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
git clone https://github.com/coolingpowder-debug/thai-bank-deposit-optimizer.git "$HOME\.agents\skills\thai-bank-deposit-optimizer"
```

**macOS / Linux**

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/coolingpowder-debug/thai-bank-deposit-optimizer.git ~/.agents/skills/thai-bank-deposit-optimizer
```

หากติดตั้ง Git ไม่ได้ ให้เลือก Code → Download ZIP บน GitHub แล้วแตกไฟล์ทั้งหมดไปยังโฟลเดอร์ `~/.agents/skills/thai-bank-deposit-optimizer` โดยมี `SKILL.md` อยู่ตรงระดับแรกของโฟลเดอร์

เปิด Codex ในสภาพแวดล้อมที่ติดตั้งไว้ แล้วเลือก Skill หรือพิมพ์คำสั่งตัวอย่าง:

```text
$thai-bank-deposit-optimizer มีเงิน 2,000,000 บาท เปรียบเทียบเงินฝาก 3–36 เดือน
เน้นผลตอบแทนสุทธิสูง ภายใต้วงเงินคุ้มครองและแบ่งเงินให้พร้อมใช้ตามกำหนด
```

สำหรับ ChatGPT ที่รองรับการนำเข้า Agent Skills ให้ใช้เมนู Skills เพื่อเพิ่ม Skill ตามสิทธิ์บัญชีและช่องทางใช้งาน (การติดตั้งและซิงก์อาจต่างกัน) ดู [คู่มือ Skills ของ OpenAI](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) และ [คู่มือสร้าง Skills](https://learn.chatgpt.com/docs/build-skills)

### ติดตั้งบน AI ค่ายอื่น

โปรเจกต์ใช้ [มาตรฐาน Agent Skills](https://agentskills.io/home) ซึ่งรองรับโฟลเดอร์ `SKILL.md` ร่วมกับไฟล์ประกอบ โดยไม่ต้องตั้ง API key เพิ่มสำหรับ Skill นี้ แต่ AI เจ้าบ้านอาจต้องสมัครบริการ เปิดสิทธิ์ค้นเว็บ หรือเปิดการใช้งาน Python เอง

| AI | ตำแหน่งติดตั้ง / วิธีใช้งาน | คู่มือทางการ |
|---|---|---|
| ChatGPT | นำเข้าโฟลเดอร์ Skill ตามเมนู Skills ของบัญชีที่รองรับ | [OpenAI](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| Codex | `~/.agents/skills/thai-bank-deposit-optimizer/` | [OpenAI](https://developers.openai.com/plugins/concepts/skills) |
| Claude Code | `~/.claude/skills/thai-bank-deposit-optimizer/` แล้วพิมพ์ `/thai-bank-deposit-optimizer` | [Claude Code](https://code.claude.com/docs/en/skills) |
| Claude (เว็บ) | ดาวน์โหลด ZIP หรือบีบอัดโฟลเดอร์ Skill ที่มี `SKILL.md` อยู่ระดับแรก เลือก Plugins → Add → Upload plugin (หรือ Customize → Skills → Create skill → Upload a skill ตามหน้าจอที่บัญชีรองรับ) | [Claude Help](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| Gemini CLI | `~/.gemini/skills/thai-bank-deposit-optimizer/` หรือ `~/.agents/skills/` ใช้คำสั่ง `/skills list` ตรวจสอบ | [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/) |
| GitHub Copilot | `~/.copilot/skills/thai-bank-deposit-optimizer/` หรือภายในโปรเจกต์ `.github/skills/thai-bank-deposit-optimizer/` แล้วถามใน Copilot Agent | [GitHub](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) |

ใช้คำสั่ง `git clone` ตามระบบปฏิบัติการด้านบน โดยเปลี่ยนปลายทางให้ตรงกับตาราง หรือดาวน์โหลด ZIP แล้วแตกโฟลเดอร์และเปลี่ยนชื่อเป็น `thai-bank-deposit-optimizer` ให้ไฟล์ `SKILL.md` และโฟลเดอร์ `assets`, `scripts`, `references` อยู่ภายในเดียวกัน หากติดตั้งแล้ว ให้ใช้ `git pull` ในโฟลเดอร์ที่ clone เพื่ออัปเดต

หลังติดตั้ง ลองพิมพ์ว่า: **ใช้ Thai Bank Deposit Optimizer เปรียบเทียบเงินฝาก 100,000 บาท 3–36 เดือน พร้อมแหล่งข้อมูลล่าสุดและ Dashboard HTML**

การรองรับรูปแบบ Skill ตรวจจากคู่มือของแต่ละแพลตฟอร์ม แต่ยังไม่ได้ทดสอบการทำงานจริงครบทุก AI หรือทุกบัญชี ผลลัพธ์อาจต่างกัน หากแพลตฟอร์มไม่รองรับ HTML/Python จะแสดงรายงาน Markdown ในแชตแทน

### Dashboard ผลลัพธ์

- รายงาน HTML โทนสว่าง เปิดในเบราว์เซอร์ได้ทั้งคอมพิวเตอร์และมือถือ
- สรุปเงินต้น ระยะฝาก จำนวนธนาคารในขอบเขตและที่ผ่านเกณฑ์
- กราฟและตารางผลตอบแทนสุทธิแยกตามระยะและกระแสเงินสดเดียวกัน พร้อมภาษี ค่าธรรมเนียม เงินคืนวันครบกำหนด ข้อกำหนด และแหล่งอ้างอิง
- แยกโปรโมชั่นที่ยังยืนยันไม่ได้ออกจากผลจัดอันดับ พร้อมตัวเลือกระยะฝาก รายละเอียดแบบขยาย และปุ่มพิมพ์/PDF
- ไม่ต้องเชื่อมต่อ API หรือโหลดไลบรารีภายนอกเพื่อเปิดไฟล์ HTML ที่สร้างแล้ว

สร้างตัวอย่างหน้าตารายงานโดยไม่ใช้ข้อมูลตลาดจริง:

```bash
python scripts/render_report.py --demo --output deposit-demo.html
```

เปิด `deposit-demo.html` ในเบราว์เซอร์ ตัวเลขและชื่อธนาคารในไฟล์สาธิตเป็นสมมติทั้งหมด สำหรับข้อมูลจริง AI ต้องค้นและตรวจสอบก่อนสร้าง JSON ตาม [สัญญาข้อมูลรายงาน](references/report.md) แล้วเรียก `python scripts/render_report.py report-data.json --output deposit-report.html` ตัวสร้าง HTML ไม่ค้นเว็บหรือยืนยันอัตราเอง

### ตัวเครื่องคำนวณ

ทดสอบจากโฟลเดอร์โปรเจกต์:

```bash
python scripts/calc_interest.py --self-test
python scripts/filter_institutions.py --self-test
python scripts/render_report.py --self-test
```

ตัวกรองขอบเขตธนาคารตรวจประเภทนิติบุคคลที่ผ่านการตรวจสอบจากแหล่งทางการแล้ว ไม่ได้ตรวจใบอนุญาตผ่าน API หรือค้นข้อมูลเอง

โปรแกรมคำนวณดอกเบี้ยอ่าน JSON จาก standard input และคำนวณดอกเบี้ยแบบไม่ทบต้นจากส่วนเงินฝากที่ระบุอัตรา จำนวนวัน ฐานปี และภาษีแล้ว ตัวอย่างสมมติ (ไม่ใช่อัตราดอกเบี้ยปัจจุบัน):

```json
{
  "segments": [
    {"principal": 10000, "rate_pct": 3, "days": 365, "year_days": 365, "tax_pct": 15},
    {"principal": 90000, "rate_pct": 0.8, "days": 365, "year_days": 365, "tax_pct": 15}
  ],
  "fees": 0
}
```

ผลตัวอย่าง: ดอกเบี้ยก่อนภาษี 1,020 บาท ภาษีประมาณ 153 บาท ดอกเบี้ยสุทธิ 867 บาท จัดเตรียมข้อมูลนี้ไว้ในไฟล์ JSON แล้วใช้คำสั่ง `python scripts/calc_interest.py < example.json` ใน Command Prompt หรือเชลล์ macOS/Linux; ใน PowerShell ใช้ `Get-Content -Raw example.json | python scripts/calc_interest.py`

### ข้อจำกัดและความเป็นส่วนตัว

- Skill ไม่ใช่แอปธนาคาร และไม่เปิดบัญชีหรือโอนเงินให้ผู้ใช้
- ต้องใช้ผู้ช่วย AI ที่มีสิทธิ์ค้นเว็บเพื่อสืบค้นข้อมูลล่าสุด ตัวคำนวณ Python ทำงานในเครื่องโดยไม่เรียก API
- ผลการเปรียบเทียบอาจไม่ครอบคลุมทุกธนาคารหรือโปรโมชั่นที่ปิดรับโดยไม่แจ้งล่วงหน้า ให้ตรวจสอบกับธนาคารก่อนฝาก
- ไม่ต้องส่งเลขบัญชี รหัสผ่าน หรือ API key ให้ Skill และไม่ควรเผยแพร่ข้อมูลการเงินส่วนตัวผ่าน Issues
- เป็นเครื่องมือช่วยค้นคว้าและคำนวณ ไม่ใช่ที่ปรึกษาทางการเงินที่ได้รับใบอนุญาต และไม่รับประกันผลตอบแทน

---

## English

A reusable Agent Skill for comparing retail deposits only at commercial banks incorporated and licensed in Thailand, including Thai-licensed virtual banks, with principal protection and liquidity considered before maximizing estimated net returns.

### Bank scope

The starting roster as of 22 December 2026 consists of 17 locally incorporated conventional commercial banks and one virtual bank. Refresh the official BOT and DPA rosters every run. Include locally incorporated foreign-owned banks; exclude foreign-bank branches, specialized state financial institutions, cooperatives and nonbanks. Mark in-scope banks without verified retail offerings; do not rank out-of-scope or unverified legal entities.

### Features

- Fresh research using official Bank of Thailand, Deposit Protection Agency, Revenue Department, and bank sources.
- Compare savings, fixed-term, digital, promotional and tax-exempt monthly deposits; capture minimums, caps, eligibility, withdrawal and maturity rules.
- Calculate net baht returns for the actual balance, interest tiers, duration and applicable tax treatment rather than advertised headline rates.
- Assess deposit protection by licensed legal bank, and suggest conditional allocations and maturity ladders with explicit assumptions.
- Includes a dependency-free Python estimator for verified, non-compounding interest segments and a self-test.

### Use

Clone the repository into `~/.agents/skills/thai-bank-deposit-optimizer` (see the OS-specific commands above), then invoke `$thai-bank-deposit-optimizer` in a supported Codex session. In ChatGPT surfaces that support standalone skill import, use their Skills import flow. Standalone skill availability and syncing vary by surface and account.

Example prompt: `Use $thai-bank-deposit-optimizer to compare current Thai bank deposits for THB 500,000 over 3–36 months, prioritizing statutory protection and net interest.`

An online research-capable assistant is required for up-to-date product data. The offline calculator estimates interest only from provided rates and dates; it does not scrape rates, store personal data, make financial transactions, or guarantee outcomes. Verify the terms with banks before acting. This project is decision support, not a licensed financial advisor.

### Install on other AI platforms

This project follows the open [Agent Skills format](https://agentskills.io/home). Install the entire folder with `SKILL.md`, `scripts`, `references`, and `assets` together. Host subscriptions, web-search permissions, and Python availability vary; the skill itself needs no extra API key.

| Client | Install location or method | Official documentation |
|---|---|---|
| Claude Code | `~/.claude/skills/thai-bank-deposit-optimizer/`; invoke `/thai-bank-deposit-optimizer` | [Claude Code](https://code.claude.com/docs/en/skills) |
| Claude web | ZIP the skill folder and use Plugins → Add → Upload plugin (or Customize → Skills → Create skill → Upload a skill, depending on UI/account) | [Claude Help](https://support.claude.com/en/articles/12512180-use-skills-in-claude) |
| Gemini CLI | `~/.gemini/skills/thai-bank-deposit-optimizer/` or `~/.agents/skills/`; check `/skills list` | [Gemini CLI](https://geminicli.com/docs/cli/using-agent-skills/) |
| GitHub Copilot | `~/.copilot/skills/thai-bank-deposit-optimizer/` or project `.github/skills/thai-bank-deposit-optimizer/`; request the skill in agent mode | [GitHub](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) |

Use the clone commands above with the target directory for your client. Alternatively download the GitHub ZIP, extract, rename the skill directory to `thai-bank-deposit-optimizer`, and move it to that location. For an existing clone, run `git pull` to update. Client support is documented by each vendor; full live end-to-end compatibility has not been tested on every client/account.

### Dashboard

The skill can create a portable, light-theme Thai HTML report with summary metrics, comparable-term net-return charts/tables, taxes, minimums, fees, maturity receipts, protection, expandable conditions, sources and an excluded/unverified watchlist. The HTML is local and self-contained; clients without Python/file delivery use a Markdown fallback.

```bash
python scripts/render_report.py --demo --output deposit-demo.html
python scripts/render_report.py --self-test
```

The demo is fictional and is not a market quote. For real research, prepare validated JSON according to [the report schema](references/report.md), then run `python scripts/render_report.py report-data.json --output deposit-report.html`. The renderer presents researched data and does not fetch or verify rates itself. It does not upload private report data.

### Project layout

- [`SKILL.md`](SKILL.md): agent instructions, research workflow, safety checks and output requirements.
- [`references/research.md`](references/research.md): official sources, product-schema checklist and calculation rules.
- [`scripts/calc_interest.py`](scripts/calc_interest.py): non-compounding interest calculator and regression checks.
- [`scripts/filter_institutions.py`](scripts/filter_institutions.py): scope filter for previously verified legal classifications and regression checks.
- [`references/report.md`](references/report.md): dashboard output contract and input schema.
- [`scripts/render_report.py`](scripts/render_report.py): self-contained HTML renderer.
- [`assets/report.html`](assets/report.html): light-theme responsive report template.
- [`agents/openai.yaml`](agents/openai.yaml): skill metadata.

### Contributing / ร่วมพัฒนา

Thai bank deposit product terms and tax rules change. Contributions that improve source coverage, calculation tests, research accuracy, and accessibility are welcome. Avoid hardcoding time-sensitive rates into the Skill, and never include personal data or secrets in issue reports.

หากเห็นว่ามีประโยชน์ กด Star ⭐ เพื่อช่วยให้คนอื่นค้นพบโปรเจกต์นี้ หรือเปิด Issue / Pull Request ได้ครับ

License: [MIT](LICENSE).
