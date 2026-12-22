#!/usr/bin/env python3
"""Render a local, Thai-language HTML comparison from researched report JSON.
This is presentation only: never fetch rates, assess licences, or infer eligibility.
"""
import argparse
from decimal import Decimal, InvalidOperation
import html
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

TEMPLATE = Path(__file__).resolve().parent.parent / "assets/report.html"
STATUSES = {
    "eligible_verified": "ยืนยันเข้าเงื่อนไข",
    "conditional": "มีเงื่อนไขเพิ่มเติม",
    "watchlist": "ยังไม่ยืนยัน",
    "excluded": "ไม่เข้าเงื่อนไข",
}
COVERAGE = {
    "verified": "มีผลิตภัณฑ์ที่ตรวจสอบได้",
    "not_verified": "ข้อมูลยังไม่ครบ",
    "no_product": "ไม่พบผลิตภัณฑ์ที่เข้าเงื่อนไข",
    "not_launched": "ยังไม่เปิดบริการที่เกี่ยวข้อง",
}


def e(value):
    return html.escape(str(value), quote=True)


def decimal(value):
    if isinstance(value, bool):
        raise ValueError("boolean is not a monetary amount")
    try:
        number = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError("invalid monetary amount") from exc
    if not number.is_finite():
        raise ValueError("nonfinite monetary amount")
    return number


def text(obj, key):
    value = obj.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError("missing text field: " + key)
    return value.strip()


def arr(obj, key):
    value = obj.get(key)
    if not isinstance(value, list):
        raise ValueError("expected list: " + key)
    return value


def money(value):
    return f"{decimal(value):,.2f}"


def amount(value):
    return "ไม่ทราบ" if value is None else money(value)


def links(items, *, require_url=False):
    if not isinstance(items, list):
        raise ValueError("sources must be a list")
    out = []
    for source in items:
        label = text(source, "label")
        url = source.get("url")
        date = text(source, "date")
        if url:
            parsed = urlsplit(url)
            if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
                raise ValueError("source URL must be public HTTPS")
            label = f'<a href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(label)}</a>'
        elif require_url:
            raise ValueError("verified research sources require HTTPS URLs")
        else:
            label = e(label)
        out.append(f"<li>{label} · {e(date)}</li>")
    if require_url and not out:
        raise ValueError("verified report requires sources")
    return "<ul class=\"list\">" + "".join(out) + "</ul>" if out else "<p class=\"sub\">ไม่มีหลักฐานที่ยืนยันได้</p>"


def bullet(items):
    return '<ul class="list">' + "".join(f"<li>{e(x)}</li>" for x in items) + "</ul>" if items else '<p class="sub">ไม่ได้ระบุ</p>'


def metric(label, value, description):
    return f'<div class="metric"><span>{e(label)}</span><strong>{e(value)}</strong><small>{e(description)}</small></div>'


def detail(row, *, require_url):
    pairs = [
        ("เงินฝากขั้นต่ำ (บาท)", amount(row["minimum"])),
        ("วันครบกำหนด/ระยะถือครอง", row["maturity"]),
        ("รูปแบบอัตราดอกเบี้ย", row["rate"]),
        ("การจ่ายดอกเบี้ย", row["payout"]),
        ("คุณสมบัติ/ข้อกำหนด", row["eligibility"]),
        ("ถอนก่อนกำหนด", row["withdrawal"]),
        ("หมดเขต/โควตา", row["availability"]),
        ("การต่ออายุ", row["renewal"]),
        ("ความคุ้มครอง", row["protection"]),
        ("เงินที่ได้รับ ณ วันครบกำหนด (บาท)", amount(row["maturity_cash"])),
        ("ยอดรับรวมตลอดระยะ (บาท)", amount(row["total_cash"])),
        ("ผลตอบแทนสุทธิต่อปี/วิธี", row["annualized"]),
    ]
    return (
        f'<details><summary>{e(row["bank"])} · {e(row["product"])} — เงื่อนไขและหลักฐาน</summary>'
        '<div class="detail-body"><dl class="detail-grid">'
        + "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in pairs)
        + '</dl><div class="sources">แหล่งข้อมูลและวันที่' + links(row["sources"], require_url=require_url)
        + "</div></div></details>"
    )


def render(data):
    mode = text(data, "mode")
    if mode not in ("demo", "research"):
        raise ValueError("mode must be demo or research")
    demo = mode == "demo"
    as_of = text(data, "as_of")
    principal = decimal(data["principal"])
    if principal <= 0:
        raise ValueError("principal must be positive")
    horizon = text(data, "horizon")
    assumptions = arr(data, "assumptions")
    risks = arr(data, "risks")
    master = links(arr(data, "sources"), require_url=not demo)
    banks = arr(data, "banks")
    coverage = {}
    for bank in banks:
        name, state = text(bank, "name"), text(bank, "status")
        if name in coverage or state not in COVERAGE:
            raise ValueError("duplicate bank or invalid coverage state")
        coverage[name] = state
    groups, watch = [], []
    seen_groups, seen_rows = set(), set()
    eligible_banks = set()
    for group in arr(data, "groups"):
        label, cashflow = text(group, "label"), text(group, "cashflow")
        if (label, cashflow) in seen_groups:
            raise ValueError("duplicate comparison group")
        seen_groups.add((label, cashflow))
        decision = text(group, "decision")
        rows = []
        for row in arr(group, "products"):
            bank, product, status = (text(row, k) for k in ("bank", "product", "status"))
            if bank not in coverage:
                raise ValueError("bank must be in the verified in-scope bank roster")
            if status not in STATUSES:
                raise ValueError("invalid product status")
            key = (bank, product, label, cashflow)
            if key in seen_rows:
                raise ValueError("duplicate product in group")
            seen_rows.add(key)
            if status != "eligible_verified":
                watch.append((label, row))
                continue
            if coverage[bank] != "verified":
                raise ValueError("eligible row must have verified coverage status")
            for k in ("rate", "maturity", "payout", "eligibility", "withdrawal",
                      "availability", "renewal", "protection", "annualized"):
                text(row, k)
            for k in ("minimum", "gross", "tax", "fees", "net", "maturity_cash", "total_cash"):
                decimal(row[k])
            if any(decimal(row[k]) < 0 for k in ("minimum","gross","tax","fees","maturity_cash","total_cash")):
                raise ValueError("minimum, gross, tax, fees and cash must be nonnegative")
            if decimal(row["minimum"]) > principal:
                raise ValueError("minimum exceeds stated principal")
            if abs(decimal(row["gross"]) - decimal(row["tax"]) - decimal(row["fees"]) - decimal(row["net"])) > Decimal("0.02"):
                raise ValueError("net interest does not reconcile with gross, tax and fees")
            if not arr(row, "sources"):
                raise ValueError("eligible rows require source evidence")
            links(row["sources"], require_url=not demo)
            rows.append(row)
            eligible_banks.add(bank)
        if rows:
            rows.sort(key=lambda r: decimal(r["net"]), reverse=True)
            groups.append((label, cashflow, decision, rows))

    notice = text(data, "notice")
    if demo:
        notice = "ข้อมูลสมมติสำหรับสาธิตหน้ารายงานเท่านั้น — ไม่ใช่อัตราดอกเบี้ยจริงหรือคำแนะนำในการฝากเงิน · " + notice
    metrics = "".join([
        metric("เงินต้น / งบเงินฝาก", "฿" + money(principal), "ตามสมมติฐานที่ระบุ"),
        metric("ระยะเวลาที่สนใจ", horizon, "จัดอันดับเฉพาะกลุ่มที่เทียบกันได้"),
        metric("ธนาคารในขอบเขต", len(coverage), "นับแยกตามนิติบุคคล"),
        metric("ธนาคารผ่านเกณฑ์จัดอันดับ", len(eligible_banks), "ในข้อมูลชุดนี้"),
    ])
    options, cards = [], []
    for idx, (label, cashflow, decision, rows) in enumerate(groups):
        options.append(f'<option value="{idx}">{e(label)} · {e(cashflow)}</option>')
        top = decimal(rows[0]["net"])
        tied = [r for r in rows if decimal(r["net"]) == top]
        topname = " / ".join(r["bank"] + " " + r["product"] for r in tied)
        bars = []
        scale = max(Decimal(0), top)
        for row in rows:
            net = decimal(row["net"])
            width = max(Decimal(0), net) / scale * 100 if scale > 0 else Decimal(0)
            bars.append(f'<div class="bar-row"><div class="bar-name">{e(row["bank"])} · {e(row["product"])}</div><div class="bar-value">฿{money(net)}</div><div class="track" aria-hidden="true"><div class="fill" style="width:{width:.2f}%"></div></div></div>')
        trs = []
        for row in rows:
            trs.append('<tr><td><b>' + e(row["bank"]) + '</b><span class="minor">' + e(row["product"]) + '</span></td>'
                       + f'<td>{e(row["rate"])}</td><td class="num">{money(row["minimum"])}</td>'
                       + "".join(f'<td class="num">{money(row[k])}</td>' for k in ("gross","tax","fees"))
                       + f'<td class="num net">{money(row["net"])}</td><td class="num">{amount(row["maturity_cash"])}</td><td class="num">{amount(row["total_cash"])}</td></tr>')
        title = "สูงสุดในชุดข้อมูลสมมติ" if demo else "สุทธิสูงสุดในกลุ่มที่ยืนยันแล้ว"
        cards.append(f'<section class="panel group" data-group="{idx}"><div class="group-head"><div><h3>{e(label)}</h3><p>{e(cashflow)}</p></div><span class="status">{"ตัวอย่าง" if demo else "ยืนยันตามหลักฐานที่ระบุ"}</span></div>'
                     + f'<div class="leader"><div><small>{title}</small><b>฿{money(top)}</b><p>{e(topname)}</p></div><p>{e(decision)}</p></div>'
                     + ('<p class="sub">แท่งแสดงดอกเบี้ยสุทธิที่ไม่ติดลบ; ค่าติดลบแสดงด้วยตัวเลขเท่านั้น</p>' if any(decimal(r["net"])<0 for r in rows) else '')
                     + '<div class="chart">' + "".join(bars) + '</div>'
                     + '<div class="table-wrap" tabindex="0" role="region" aria-label="ตารางผลตอบแทน"><table><thead><tr><th scope="col">ธนาคาร / บัญชี</th><th scope="col">อัตราต่อปี</th><th scope="col" class="num">ขั้นต่ำ</th><th scope="col" class="num">ก่อนภาษี</th><th scope="col" class="num">ภาษี</th><th scope="col" class="num">ค่าธรรมเนียม</th><th scope="col" class="num">สุทธิ</th><th scope="col" class="num">รับวันครบกำหนด</th><th scope="col" class="num">รับรวมตลอดสัญญา</th></tr></thead><tbody>'
                     + "".join(trs) + '</tbody></table></div><p class="sub" style="margin-top:7px">หน่วยบาท · เงินรับรวมตลอดสัญญาอาจรวมผลตอบแทนที่ได้รับก่อนวันครบกำหนด</p><div class="details">'
                     + "".join(detail(r, require_url=not demo) for r in rows) + '</div></section>')
    watch_html = []
    for label, row in watch:
        reason = text(row, "reason")
        watch_html.append(f'<div class="watch-row"><h3>{e(row["bank"])} · {e(row["product"])} <span class="status warn">{STATUSES[row["status"]]}</span></h3><p>{e(label)} · อัตรา: {e(row.get("rate") or "ไม่ทราบ")} · ขั้นต่ำ: {amount(row.get("minimum"))}</p><p>{e(reason)}</p>' + links(row.get("sources", [])) + "</div>")
    coverage_html = '<div class="coverage-list">' + "".join(f'<div class="coverage-bank"><b>{e(k)}</b><span>{COVERAGE[v]}</span></div>' for k,v in coverage.items()) + "</div>"
    replacements = {
        "AS_OF": e(as_of), "NOTICE": '<div class="alert">' + e(notice) + "</div>", "METRICS": metrics,
        "OPTIONS": "".join(options), "GROUPS": "".join(cards) or '<section class="panel empty">ไม่มีตัวเลือกที่ผ่านเกณฑ์ยืนยันในรายงานนี้</section>',
        "WATCH": "".join(watch_html) or '<p class="sub">ไม่มีรายการที่แยกไว้ในข้อมูลชุดนี้</p>',
        "RISKS": bullet(risks), "ASSUMPTIONS": bullet(assumptions),
        "COVERAGE": coverage_html, "MASTER_SOURCES": master,
    }
    return re.sub(r"@@([A-Z_]+)@@", lambda match: replacements[match.group(1)], TEMPLATE.read_text(encoding="utf-8"))


def demo_data():
    src = [{"label":"ตัวเลขสมมติ ไม่ใช่ประกาศธนาคาร","date":"สาธิตเท่านั้น"}]
    def product(bank, name, rate, gross, months):
        tax = decimal(gross) * Decimal(".15")
        net = decimal(gross) - tax
        return dict(bank=bank, product=name, status="eligible_verified", minimum=1000, rate=rate,
                    gross=str(gross), tax=str(tax), fees=0, net=str(net),
                    maturity_cash=str(100000+net), total_cash=str(100000+net),
                    maturity=f"ครบ {months} เดือน (สมมติ)", payout="จ่ายเมื่อครบกำหนด",
                    eligibility="สมมติว่าผ่านเงื่อนไข", withdrawal="สมมติว่าถอนก่อนครบกำหนดได้ดอกเบี้ยต่ำลง",
                    availability="ตัวอย่างเท่านั้น", renewal="สมมติว่าไม่ต่ออายุ",
                    protection="สมมติว่าเป็นเงินฝากที่คุ้มครองและไม่มีเงินฝากเดิม",
                    annualized=f"{net*12/months/1000:.3f}% ต่อปี (เทียบแบบไม่ทบต้น)", sources=src)
    return dict(mode="demo", as_of="ตัวอย่างรายงาน · ไม่ใช่ข้อมูลตลาด", principal=100000, horizon="3–12 เดือน",
        notice="ชื่อธนาคาร อัตรา และวงเงินทั้งหมดเป็นตัวอย่างเพื่อแสดงวิธีอ่านรายงาน",
        assumptions=["เงินก้อน 100,000 บาท ไม่ฝากเพิ่มและไม่ทบต้น", "ภาษีสมมติ 15% ไม่มีค่าธรรมเนียม", "ใช้เดือน/12 เพื่อสาธิตเท่านั้น; รายงานจริงต้องใช้จำนวนวันและเงื่อนไขตามธนาคาร"],
        risks=["ความคุ้มครองขึ้นอยู่กับประเภทบัญชีและยอดรวมต่อสถาบันตามกฎปัจจุบัน", "พิจารณาความจำเป็นในการใช้เงินก่อนครบกำหนด", "ตรวจอัตรา โปรโมชั่น และเงื่อนไขจริงก่อนฝาก"],
        sources=src, banks=[dict(name=f"ธนาคารตัวอย่าง {ch}",status="verified" if ch!="D" else "not_verified") for ch in "ABCD"],
        groups=[dict(label="6 เดือน", cashflow="ฝากเงินก้อนครั้งเดียว · จ่ายเมื่อครบกำหนด",
            decision="ตัวอย่างวิธีอ่าน: เปรียบเทียบดอกเบี้ยสุทธิร่วมกับเงื่อนไขการถอนและความคุ้มครอง",
            products=[product("ธนาคารตัวอย่าง A","ประจำพิเศษ","1.20%",600,6),
            product("ธนาคารตัวอย่าง B","ประจำออนไลน์","1.10%",550,6),product("ธนาคารตัวอย่าง C","ประจำทั่วไป","0.80%",400,6),
            dict(bank="ธนาคารตัวอย่าง D", product="โปรโมชั่น", status="watchlist", rate="1.50%", minimum=None,
                reason="ยังไม่ทราบยอดขั้นต่ำและสถานะการเปิดรับ จึงไม่นำมาจัดอันดับ",sources=src)]),
            dict(label="3 เดือน",cashflow="ฝากเงินก้อนครั้งเดียว · จ่ายเมื่อครบกำหนด",decision="ตัวอย่างระยะสั้นสำหรับเปรียบเทียบภายในกลุ่ม",
            products=[product("ธนาคารตัวอย่าง B","ประจำ","0.80%",200,3),product("ธนาคารตัวอย่าง C","ประจำ","0.60%",150,3)]),
            dict(label="12 เดือน",cashflow="ฝากเงินก้อนครั้งเดียว · จ่ายเมื่อครบกำหนด",decision="ตัวอย่างระยะกลาง ไม่สรุปว่าคุ้มกว่าระยะสั้นจากผลตอบแทนรวม",
            products=[product("ธนาคารตัวอย่าง A","ประจำ","1.10%",1100,12),product("ธนาคารตัวอย่าง C","ประจำ","1.00%",1000,12)])])


def self_test():
    data = demo_data()
    assert "ข้อมูลสมมติ" in render(data)
    assert '฿510.00' in render(data)
    assert 'data-group="2"' in render(data)
    data["groups"][0]["products"][0]["product"] = "<script>alert(1)</script>"
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in render(data)
    data["groups"][0]["products"][0]["net"] = 999
    try:
        render(data)
    except ValueError:
        pass
    else:
        raise AssertionError("inconsistent calculation must fail")
    data=demo_data()
    data["groups"][0]["products"][0]["sources"]=[{"label":"unsafe","date":"test","url":"javascript:alert(1)"}]
    try:
        render(data)
    except ValueError:
        pass
    else:
        raise AssertionError("unsafe URL must fail")
    print("PASS: demo rendering, net arithmetic, groups, escaping, unsafe URL rejection")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", help="researched JSON report input (stdin if omitted)")
    parser.add_argument("--output", help="output HTML file (stdout if omitted)")
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    else:
        try:
            data = demo_data() if args.demo else json.loads(Path(args.input).read_text(encoding="utf-8") if args.input else sys.stdin.read())
            result = render(data)
            if args.output:
                Path(args.output).write_text(result, encoding="utf-8")
            else:
                print(result)
        except (ValueError, KeyError, TypeError, ArithmeticError) as exc:
            parser.error(str(exc))
