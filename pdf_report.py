import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os, urllib.request

W, H = A4
CREAM = HexColor("#FFF8E7"); SURFACE = HexColor("#FFFEFA"); INK = HexColor("#4B3621"); INK_MUTED = HexColor("#8A6F52")
TAN_DEEP = HexColor("#A66A1C"); HAIRLINE = HexColor("#D8C7A8")

FONT_DIR = "/usr/share/fonts/truetype/nanum"
reg_path = os.path.join(FONT_DIR, "NanumGothic.ttf")
bold_path = os.path.join(FONT_DIR, "NanumGothicBold.ttf")
italic_path = os.path.join(FONT_DIR, "NanumGothic.ttf")
pdfmetrics.registerFont(TTFont("KR", reg_path))
pdfmetrics.registerFont(TTFont("KR-Bold", bold_path))
pdfmetrics.registerFont(TTFont("KR-Italic", italic_path))
kr_prop = fm.FontProperties(fname=reg_path)
kr_bold_prop = fm.FontProperties(fname=bold_path)

REPORT_DATE = "2026.11.15"
REPORT_RANGE = "2026.11.09 - 11.15"
OUT_PDF = "docs/reports/2026-11-15-ice-cream-trends.pdf"
COUNTRIES = [
    {
        'key': 'kr',
        'name': '한국',
        'flavor': '초코',
        'soft': '#EFDDD0',
        'mid': '#C89173',
        'deep': '#6B4226',
        'headline': '배스킨라빈스·빙그레, 수능 시즌 겨냥 한정판으로 겨울 초입 공략',
        'summary_paragraphs': ["11월 수능(19일)을 앞두고 배스킨라빈스와 빙그레가 응원 메시지를 담은 한정판 패키지를 잇따라 내놨다. 배스킨라빈스는 산리오와 협업한 마이멜로디·쿠로미 테마 아이스크림 모드를 11월 한 달간 운영하며 캐릭터 굿즈로 화제를 모았다. 한편 오뚜기의 '순후추콘'은 올여름 SNS 레시피 밈이 실제 제품으로 출시된 뒤에도 유튜브 쇼츠·릴스 리뷰가 꾸준히 올라오며 바이럴이 이어지고 있다."],
        'flavor_bars': [
            ['초코', 4],
            ['복숭아', 2],
            ['레몬', 2],
            ['커피', 2],
            ['딸기', 2],
        ],
        'pack_bars': [
            ['콜라보 패키지', 3],
            ['선물세트', 2],
            ['수능 한정 키트', 2],
            ['미니컵', 2],
            ['파인트', 1],
        ],
        'content_bars': [
            ['순후추콘 유튜브 쇼츠 리뷰(일부 영상)', 109],
            ['배스킨라빈스 산리오 콜라보 보도', 8],
            ['빙그레 부라보 수능응원 보도', 5],
            ['세븐일레븐 2+1 프로모션 정리', 4],
            ['CU 수능 상품 보도', 3],
        ],
        'refs_intro': '이번 주 한국 섹션은 배스킨라빈스·빙그레의 수능 시즌 한정판, 오뚜기 순후추콘 바이럴, 세븐일레븐 프로모션 소식을 중심으로 조사했다.',
        'refs': [
            {
                'num': 1,
                'title': '배스킨라빈스 산리오 콜라보 공식 소개',
                'note': '배스킨라빈스 마이멜로디·쿠로미 산리오 콜라보 아이스크림 모드 소개',
                'kind': '기사',
                'thumb_url': None,
            },
            {
                'num': 2,
                'title': '빙그레 부라보 수능 한정판 기사',
                'note': '빙그레 부라보 수능 응원 한정판 패키지 소식',
                'kind': '기사',
                'thumb_url': None,
            },
            {
                'num': 3,
                'title': '순후추콘 바이럴 분석 기사(캐릿)',
                'note': '오뚜기 순후추콘 유튜브 쇼츠 바이럴 지속 분석',
                'kind': '기사',
                'thumb_url': None,
            },
            {
                'num': 4,
                'title': '세븐일레븐 11월 행사 리스트(pyony)',
                'note': '세븐일레븐 11월 한스쿱 솔티드카라멜콘 2+1 행사 정보',
                'kind': '기사',
                'thumb_url': None,
            },
        ],
    },
    {
        'key': 'us',
        'name': '미국',
        'flavor': '바닐라',
        'soft': '#FFFBEF',
        'mid': '#F3E3B8',
        'deep': '#B8912A',
        'headline': "미국, 홀리데이 시즌 신제품 쏟아지며 '바닐라·진저브레드' 강세",
        'summary_paragraphs': ['제니스, 팻보이, 클레멘타인즈 등 프리미엄·로컬 브랜드들이 일제히 홀리데이 한정판을 출시하며 시즌 경쟁이 본격화됐다. 바닐라 베이스에 토피·진저브레드·캐러멜을 더한 디저트형 조합이 공통된 흐름으로 나타났다. SNS에서는 크루아상 아이스크림 조합이 올해 내내 꾸준한 화제성을 유지하고 있다.'],
        'flavor_bars': [
            ['바닐라', 6],
            ['진저브레드', 5],
            ['캐러멜', 4],
            ['페퍼민트', 3],
            ['펌킨스파이스', 2],
        ],
        'pack_bars': [
            ['홀리데이 기프트박스', 5],
            ['6입 샌드위치팩', 4],
            ['콜라보 듀오팩', 3],
            ['시즌 한정 보드', 3],
            ['미니컵 세트', 2],
        ],
        'content_bars': [
            ['제니스 홀리데이 신상 보도', 6],
            ['팻보이 홀리데이 샌드위치 보도', 5],
            ['콜드스톤 가을 메뉴 보도', 4],
            ['탤런티 신규 2종 보도', 3],
            ['크루아상 아이스크림 SNS 화제', 3],
        ],
        'refs_intro': '이번 주 미국 섹션은 제니스·팻보이·콜드스톤·탤런티의 홀리데이 시즌 신상 보도와 크루아상 아이스크림 SNS 화제를 중심으로 조사했다.',
        'refs': [
            {
                'num': 1,
                'title': "FoodBev - Jeni's Splendid Holiday Flavor",
                'note': '제니스 스티키 토피 푸딩 홀리데이 맛 출시 소식',
                'kind': '기사',
                'thumb_url': None,
            },
            {
                'num': 2,
                'title': 'FoodBev - FatBoy Peppermint & Gingerbread Sandwiches',
                'note': '팻보이 페퍼민트·진저브레드 한정판 샌드위치 출시 소식',
                'kind': '기사',
                'thumb_url': None,
            },
            {
                'num': 3,
                'title': 'TrendHunter - Nostalgic Fall Ice Creams',
                'note': '콜드스톤 추억의 가을 메뉴 전국 판매 소식',
                'kind': '기사',
                'thumb_url': None,
            },
            {
                'num': 4,
                'title': 'Current - Talenti Two New Flavors',
                'note': '탤런티 윈터컴포트·트로피컬게터웨이 신규 2종 소식',
                'kind': '기사',
                'thumb_url': None,
            },
            {
                'num': 5,
                'title': 'Free Press Journal - Viral Croissant Ice Cream',
                'note': '크루아상 아이스크림 SNS 바이럴 지속 기사',
                'kind': '기사',
                'thumb_url': None,
            },
        ],
    },
    {
        'key': 'jp',
        'name': '일본',
        'flavor': '말차',
        'soft': '#E8F0DE',
        'mid': '#A9C98B',
        'deep': '#5B7F3A',
        'headline': '일본, 11월 신상 러시…말차·호지차 풍미가 대세',
        'summary_paragraphs': ['세븐일레븐은 11월 한 달간 캐러멜 멜트바, 호지차 모나카, 하겐다즈 콜라보 말차 타르트 등 신제품을 잇따라 선보이며 가을·겨울 시즌 라인업을 강화했다. 배스킨라빈스는 버터스카치 토피 신메뉴와 산리오 콜라보 캠페인으로 화제를 모았고, 롯데 유키미다이후쿠는 45주년을 맞아 새 앰배서더를 발표하며 브랜드 리프레시에 나섰다. 전반적으로 말차·호지차 등 차 계열 풍미가 이번 달 신제품의 중심 키워드로 떠올랐다.'],
        'flavor_bars': [
            ['말차', 5],
            ['초코', 4],
            ['캐러멜', 3],
            ['호지차', 3],
            ['딸기', 2],
        ],
        'pack_bars': [
            ['모나카', 3],
            ['바 형태', 3],
            ['콜라보 디자인', 2],
            ['샌드형', 2],
            ['타르트컵', 2],
        ],
        'content_bars': [
            ['세븐일레븐 11월 신상 5종 정리 보도', 10],
            ['배스킨라빈스 버터스카치·산리오 콜라보 보도', 6],
            ['유키미다이후쿠 45주년 앰배서더 보도', 5],
            ['편의점 신작 아이스 특집(패션프레스)', 4],
            ['Impress Watch 아이스크림 특집', 3],
        ],
        'refs_intro': '이번 주 일본 섹션은 세븐일레븐의 11월 신상 러시, 배스킨라빈스 신메뉴, 유키미다이후쿠 45주년 소식을 중심으로 조사했다.',
        'refs': [
            {
                'num': 1,
                'title': '7-Eleven Japan 11월 신작 아이스 정리 (bestcalendar)',
                'note': '세븐일레븐 11월 신상 5종(캐러멜멜트바 등) 정리 기사',
                'kind': '기사',
                'thumb_url': None,
            },
            {
                'num': 2,
                'title': '사ーティワン 11월 신작 발표 (bestcalendar)',
                'note': '배스킨라빈스 로열 버터스카치 앤 토피·산리오 콜라보 소식',
                'kind': '기사',
                'thumb_url': None,
            },
            {
                'num': 3,
                'title': '유키미다이후쿠 45주년 앰배서더 기사 (bestcalendar)',
                'note': '롯데 유키미다이후쿠 45주년 새 앰배서더 발표 기사',
                'kind': '기사',
                'thumb_url': None,
            },
            {
                'num': 4,
                'title': 'Impress Watch 아이스크림 특집',
                'note': 'Impress Watch 아이스크림 신상 특집',
                'kind': '기사',
                'thumb_url': None,
            },
            {
                'num': 5,
                'title': 'Fashion Press 편의점 신작 아이스 특집',
                'note': '편의점 신작 아이스 특집(Fashion Press)',
                'kind': '기사',
                'thumb_url': None,
            },
        ],
    },
]
OVERVIEW = {
    "highlights": [
        ('#6B4226', '한국: 수능 시즌 겨냥 배스킨라빈스·빙그레 한정판, 오뚜기 순후추콘 바이럴 지속'),
        ('#B8912A', '미국: 제니스·팻보이 등 홀리데이 시즌 바닐라·진저브레드 신상 쏟아져'),
        ('#5B7F3A', '일본: 세븐일레븐 11월 신상 러시 속 말차·호지차 풍미 강세'),
    ],
    "table_rows": [
        ('한국', '초코', '3', '1', '초코', '#EFDDD0'),
        ('미국', '바닐라', '4', '1', '바닐라', '#FFFBEF'),
        ('일본', '말차', '7', '0', '말차', '#E8F0DE'),
    ],
    "analysis": '이번 주 세 시장을 종합하면, 한국은 11월 19일 수능을 앞두고 배스킨라빈스와 빙그레가 응원 한정판을 나란히 출시하며 시즌 마케팅에 집중한 가운데, 오뚜기 순후추콘은 제품화 이후에도 유튜브 쇼츠 바이럴이 꺾이지 않고 이어졌다. 미국은 제니스·팻보이·클레멘타인즈 등 프리미엄 브랜드들이 일제히 홀리데이 한정 라인업을 내놓으며 바닐라에 진저브레드·토피·캐러멜을 더한 디저트형 조합이 공통된 흐름으로 자리잡았다. 일본은 세븐일레븐이 한 달 내내 신상을 쏟아내며 11월 신상 발표를 주도했고, 말차·호지차 등 차 계열 풍미가 하겐다즈·배스킨라빈스 신메뉴까지 이어지며 가을·겨울 시즌의 대표 키워드로 떠올랐다. 브랜드 모니터링에서는 세븐일레븐이 전주 대비 4건 늘며 가장 가파른 상승세를 보였고, 배스킨라빈스도 소폭 늘었지만 빙그레는 전주보다 언급이 줄며 대비를 이뤘다. 세 시장 모두 연말 시즌 한정판과 편의점 중심의 신제품 발표가 두드러졌으며, 다음 주에도 수능·홀리데이 관련 마케팅과 차 계열 맛 트렌드가 이어질 가능성이 높다.',
}
os.makedirs(os.path.dirname(OUT_PDF), exist_ok=True)
c = canvas.Canvas(OUT_PDF, pagesize=A4)
TMP = os.path.join(os.path.dirname(OUT_PDF) or ".", "_pdf_tmp")
os.makedirs(TMP, exist_ok=True)

def bg():
    c.setFillColor(CREAM); c.rect(0, 0, W, H, fill=1, stroke=0)

def wrap_text(text, font, size, max_width):
    c.setFont(font, size)
    lines, cur = [], ""
    for ch in text:
        test = cur + ch
        if c.stringWidth(test, font, size) > max_width and cur:
            lines.append(cur); cur = ch
        else:
            cur = test
    if cur: lines.append(cur)
    return lines

def draw_paragraph(text, x, y, max_width, font="KR", size=10, leading=15.5, color=INK):
    c.setFont(font, size); c.setFillColor(color)
    for line in wrap_text(text, font, size, max_width):
        c.drawString(x, y, line); y -= leading
    return y

def draw_box(x, y, w, h, radius=3.5*mm):
    c.setFillColor(SURFACE); c.roundRect(x, y, w, h, radius, fill=1, stroke=0)
    c.setStrokeColor(HAIRLINE); c.setLineWidth(0.6); c.roundRect(x, y, w, h, radius, fill=0, stroke=1)

def draw_boxed_paragraphs(paras, x, y, box_width, font="KR", size=10, leading=15.5, color=INK, pad=6*mm, gap=3*mm):
    all_lines = [wrap_text(p, font, size, box_width - 2*pad) for p in paras]
    total_lines = sum(len(l) for l in all_lines)
    box_h = total_lines*leading + 2*pad + (len(paras)-1)*4*mm
    draw_box(x, y-box_h, box_width, box_h)
    ty = y - pad - size*0.8
    c.setFont(font, size); c.setFillColor(color)
    for lines in all_lines:
        for line in lines:
            c.drawString(x+pad, ty, line); ty -= leading
        ty -= 4*mm
    return y - box_h - gap

def hexrgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i+2], 16)/255 for i in (0,2,4))

def lerp(c1, c2, t):
    return tuple(a+(b-a)*t for a,b in zip(c1,c2))

def draw_tri_gradient(x, y, w, h, hex1, hex2, hex3, steps=140):
    c1_, c2_, c3_ = hexrgb(hex1), hexrgb(hex2), hexrgb(hex3)
    sw = w/steps
    for i in range(steps):
        t = i/(steps-1)
        col = lerp(c1_, c2_, t/0.5) if t < 0.5 else lerp(c2_, c3_, (t-0.5)/0.5)
        c.setFillColorRGB(*col); c.rect(x+i*sw, y, sw+0.6, h, fill=1, stroke=0)

def download_thumb(url, dest):
    try:
        urllib.request.urlretrieve(url, dest)
        return dest
    except Exception:
        return None

def draw_thumb_or_placeholder(x, y, size, url, kind_label, accent_hex):
    path = None
    if url:
        path = download_thumb(url, os.path.join(TMP, f"thumb_{abs(hash(url))}.jpg"))
    if path and os.path.exists(path):
        try:
            c.drawImage(path, x, y, width=size, height=size, mask='auto', preserveAspectRatio=True, anchor='c')
            return
        except Exception:
            pass
    c.setFillColor(HexColor(accent_hex))
    c.roundRect(x, y, size, size, 2*mm, fill=1, stroke=0)
    c.setFont("KR-Bold", 8); c.setFillColor(SURFACE)
    c.drawCentredString(x+size/2, y+size/2-3, kind_label)

def make_bar_chart(path, labels, values, color, title):
    fig, ax = plt.subplots(figsize=(3.1, 2.0), dpi=200)
    ypos = list(range(len(labels)))
    ax.barh(ypos[::-1], values, color=color, height=0.55)
    ax.set_yticks(ypos[::-1]); ax.set_yticklabels(labels, fontproperties=kr_prop, fontsize=8)
    ax.set_title(title, fontproperties=kr_bold_prop, fontsize=9, loc="left", color="#4B3621")
    for s in ["top","right","left"]: ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#D8C7A8")
    ax.tick_params(colors="#4B3621", labelsize=7.5); ax.set_xticks([])
    for i, v in enumerate(values[::-1]):
        ax.text(v+max(values)*0.02, i, str(v), va="center", fontsize=7.5, color="#4B3621")
    fig.tight_layout(); fig.savefig(path, transparent=True); plt.close(fig)

margin = 14*mm

bg()
fx0, fy0, fx1, fy1 = margin, margin, W-margin, H-margin
c.setStrokeColor(INK); c.setLineWidth(1.4); c.rect(fx0, fy0, fx1-fx0, fy1-fy0, fill=0, stroke=1)
c.setLineWidth(0.5); c.rect(fx0+3*mm, fy0+3*mm, fx1-fx0-6*mm, fy1-fy0-6*mm, fill=0, stroke=1)

c.setFont("KR-Italic", 12); c.setFillColor(INK_MUTED)
c.drawCentredString(W/2, H-58*mm, "SCOOP REPORT")
c.drawCentredString(W/2, H-65*mm, "Weekly Ice Cream Intelligence")

c.setFont("KR-Bold", 40); c.setFillColor(INK)
c.drawCentredString(W/2, H-100*mm, "아이스크림")
c.drawCentredString(W/2, H-116*mm, "트렌드 리포트")

c.setFont("KR", 11); c.setFillColor(INK_MUTED)
c.drawCentredString(W/2, H-132*mm, f"{REPORT_DATE}  ·  한국 · 미국 · 일본 3개 시장 종합")

band_h = 46*mm
mids = [ctry["mid"] for ctry in COUNTRIES] + ["#B7CE8C", "#C98A7C"]
draw_tri_gradient(fx0+3*mm, fy0+3*mm, fx1-fx0-6*mm, band_h, mids[0], mids[1], mids[2])
cx, cy = W/2, fy0+3*mm+band_h/2
c.setFillColor(SURFACE); c.circle(cx, cy, 13*mm, fill=1, stroke=0)
c.setFillColor(TAN_DEEP); c.circle(cx, cy-2*mm, 5.2*mm, fill=1, stroke=0)
p = c.beginPath(); p.moveTo(cx-4.2*mm, cy-1*mm); p.lineTo(cx+4.2*mm, cy-1*mm); p.lineTo(cx, cy-11*mm); p.close()
c.drawPath(p, fill=1, stroke=0)
c.showPage()

bg()
top = H-20*mm
c.setFont("KR-Bold", 10); c.setFillColor(INK_MUTED)
c.drawString(margin, top, "SCOOP REPORT"); c.drawRightString(W-margin, top, "02")
c.setStrokeColor(HAIRLINE); c.line(margin, top-4*mm, W-margin, top-4*mm)

y = top-16*mm
colw = (W-2*margin-10*mm)/2
c.setFont("KR-Bold", 11); c.setFillColor(INK); c.drawString(margin, y, "리포트 정보")
info_rows = [("리포트","주간 아이스크림 트렌드"), ("기간",REPORT_RANGE), ("발행일",f"{REPORT_DATE} (월)"), ("작성","Scoop Report 자동 리서치")]
box1_top = y-6*mm
box1_h = len(info_rows)*7*mm + 8*mm
draw_box(margin, box1_top-box1_h, colw, box1_h)
y2 = box1_top-6*mm
for label, val in info_rows:
    c.setFont("KR", 9); c.setFillColor(INK_MUTED); c.drawString(margin+5*mm, y2, label)
    c.setFont("KR", 9.5); c.setFillColor(INK); c.drawString(margin+27*mm, y2, val)
    y2 -= 7*mm

x2 = margin+colw+10*mm
c.setFont("KR-Bold", 11); c.setFillColor(INK); c.drawString(x2, y, "이번 주 하이라이트")
box2_h = len(OVERVIEW["highlights"])*12*mm + 6*mm
draw_box(x2, box1_top-box2_h, colw, box2_h)
yy = box1_top-9*mm
for col, text in OVERVIEW["highlights"]:
    c.setFillColor(HexColor(col)); c.circle(x2+6.2*mm, yy+1.2*mm, 1.2*mm, fill=1, stroke=0)
    c.setFont("KR", 9.3); c.setFillColor(INK)
    for i, line in enumerate(wrap_text(text, "KR", 9.3, colw-14*mm)):
        c.drawString(x2+10*mm, yy-i*5.2*mm, line)
    yy -= 12*mm

y = box1_top-box1_h-12*mm
c.setFont("KR-Bold", 11); c.setFillColor(INK); c.drawString(margin, y, "국가별 요약 대시보드"); y -= 6*mm
headers = ["국가","시그니처 맛","신제품","바이럴","Top 키워드"]
colws = [22*mm, 34*mm, 20*mm, 20*mm, 60*mm]
draw_tri_gradient(margin, y-7*mm, sum(colws), 7*mm, COUNTRIES[0]["deep"], "#7E9A4E", "#8C3A2E")
cx0 = margin
c.setFont("KR-Bold", 9); c.setFillColor(SURFACE)
for h, w in zip(headers, colws):
    c.drawString(cx0+3*mm, y-5*mm, h); cx0 += w
ry = y-7*mm
for name, flavor, new, viral, kw, soft in OVERVIEW["table_rows"]:
    c.setFillColor(HexColor(soft)); c.rect(margin, ry-8*mm, sum(colws), 8*mm, fill=1, stroke=0)
    cx0 = margin
    for v, w in zip([name, flavor, new, viral, kw], colws):
        c.setFont("KR", 9); c.setFillColor(INK); c.drawString(cx0+3*mm, ry-5.5*mm, v); cx0 += w
    ry -= 8*mm
c.setStrokeColor(HAIRLINE); c.setLineWidth(0.6)
c.roundRect(margin, ry, sum(colws), (y-7*mm)-ry+7*mm, 3.5*mm, fill=0, stroke=1)

y = ry-12*mm
c.setFont("KR-Bold", 11); c.setFillColor(INK); c.drawString(margin, y, "종합 분석"); y -= 7*mm
draw_boxed_paragraphs([OVERVIEW["analysis"]], margin, y, W-2*margin, size=9.8, leading=15.5)
c.showPage()

page_num = 3
for ctry in COUNTRIES:
    bg()
    top = H-20*mm
    c.setFont("KR-Bold", 10); c.setFillColor(INK_MUTED)
    c.drawString(margin, top, f"SCOOP REPORT · {ctry['name']}"); c.drawRightString(W-margin, top, f"{page_num:02d}")
    c.setStrokeColor(HAIRLINE); c.line(margin, top-4*mm, W-margin, top-4*mm)

    y = top-14*mm
    c.setFillColor(HexColor(ctry["soft"])); c.rect(margin, y-16*mm, W-2*margin, 16*mm, fill=1, stroke=0)
    c.setFont("KR-Bold", 9); c.setFillColor(HexColor(ctry["deep"]))
    c.drawString(margin+6*mm, y-6*mm, f"이주의 시그니처 · {ctry['flavor']}")
    c.setFont("KR-Bold", 15); c.setFillColor(INK)
    c.drawString(margin+6*mm, y-13*mm, ctry["headline"])

    y -= 22*mm
    y = draw_boxed_paragraphs(ctry["summary_paragraphs"], margin, y, W-2*margin, size=10, leading=15.5)

    y -= 4*mm
    c.setFont("KR-Bold", 10.5); c.setFillColor(INK); c.drawString(margin, y, "차트로 보는 이번 주"); y -= 6*mm
    f1 = os.path.join(TMP, f"{ctry['key']}_c1.png"); f2 = os.path.join(TMP, f"{ctry['key']}_c2.png"); f3 = os.path.join(TMP, f"{ctry['key']}_c3.png")
    fl = [x[0] for x in ctry["flavor_bars"]]; fv = [x[1] for x in ctry["flavor_bars"]]
    pl = [x[0] for x in ctry["pack_bars"]]; pv = [x[1] for x in ctry["pack_bars"]]
    cl = [x[0] for x in ctry["content_bars"]]; cvv = [x[1] for x in ctry["content_bars"]]
    make_bar_chart(f1, fl, fv, ctry["deep"], "맛(Flavor) Top 5")
    make_bar_chart(f2, pl, pv, ctry["mid"], "패키징 Top 5")
    make_bar_chart(f3, cl, cvv, ctry["deep"], "콘텐츠별 조회/추천수(만)")
    chart_w = (W-2*margin-2*8*mm-2*6*mm)/3; img_h = chart_w*0.65
    chart_box_h = img_h + 12*mm
    draw_box(margin, y-chart_box_h, W-2*margin, chart_box_h)
    for i, img in enumerate([f1, f2, f3]):
        cxp = margin+6*mm+i*(chart_w+8*mm)
        c.drawImage(img, cxp, y-6*mm-img_h, width=chart_w, height=img_h, mask='auto')
    y -= chart_box_h+10*mm

    c.setFont("KR-Bold", 10.5); c.setFillColor(INK); c.drawString(margin, y, "참고자료 분석"); y -= 6*mm
    thumb_sz = 16*mm; pad = 6*mm
    intro_lines = wrap_text(ctry["refs_intro"], "KR", 9, W-2*margin-2*pad)
    refs_box_h = len(intro_lines)*13 + 5*mm + len(ctry["refs"])*(thumb_sz+5*mm) + 2*pad
    draw_box(margin, y-refs_box_h, W-2*margin, refs_box_h)
    y -= pad
    c.setFont("KR", 9); c.setFillColor(INK_MUTED)
    for line in intro_lines:
        c.drawString(margin+pad, y-8, line); y -= 13
    y -= 5*mm
    for ref in ctry["refs"]:
        row_top = y
        draw_thumb_or_placeholder(margin+pad, row_top-thumb_sz+2, thumb_sz, ref["thumb_url"], ref["kind"], ctry["deep"])
        tx0 = margin+pad+thumb_sz+4*mm
        c.setFont("KR-Bold", 9); c.setFillColor(INK)
        c.drawString(tx0, row_top, f"{ref['num']}.  {ref['title']}")
        ny = draw_paragraph(ref["note"], tx0, row_top-5*mm, W-margin-pad-tx0, size=8.5, leading=12.5, color=INK_MUTED)
        y = min(ny, row_top-thumb_sz)-5*mm

    c.showPage()
    page_num += 1

c.save()
