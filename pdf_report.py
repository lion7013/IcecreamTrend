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

REPORT_DATE = "2026.12.13"
REPORT_RANGE = "2026.12.07 - 12.13"
OUT_PDF = "docs/reports/2026-12-13-ice-cream-trends.pdf"
COUNTRIES = [
  { 'key': 'kr',
    'name': '한국',
    'flavor': '초코',
    'soft': '#EFDDD0',
    'mid': '#C89173',
    'deep': '#6B4226',
    'headline': "스타벅스X하겐다즈 크리스마스 케이크로 연말 시즌 공략",
    'summary_paragraphs': [
      "이번 주 한국 아이스크림 시장은 스타벅스 코리아가 한국하겐다즈와 협업한 크리스마스 아이스크림 케이크 라인업으로 움직였다. 12월 17일까지 사전 예약을 받고 21일부터 25일 사이 수령할 수 있는 이번 케이크는 3만 8천원대부터 구성돼 연말 선물·모임 수요를 겨냥했다. 같은 기간 배스킨라빈스의 12월 이달의 맛 '길리안 헤이즐넛 프랄린'도 출시 2주차에 접어들며 초콜릿 디저트 라인의 인기를 이어가고 있다.",
      "편의점 채널에서는 세븐일레븐이 빙그레 엔초바·나뚜루 딸기컵 등을 2+1 행사로 내놓으며 겨울철 아이스크림 프로모션을 넓혔다. 업계 관계자는 12월 들어 날씨가 예년보다 온화해 핫팩 발주는 줄고 스무디·아이스크림 발주가 늘었다고 전했다. SNS에서는 입체적인 과일 모양의 국산 '3D 프루트 아이스'가 포토제닉한 비주얼로 일본 SNS까지 확산하며 K-디저트의 해외 화제성을 보여줬다."
    ],
    'flavor_bars': [['초코', 3], ['바닐라', 2], ['딸기', 2], ['망고', 1], ['요거트', 1]],
    'pack_bars': [['케이크', 2], ['바', 2], ['콘', 1], ['샌드/마카롱', 2], ['컵', 1]],
    'content_bars': [['3D 프루트 아이스 일본 확산 콘텐츠(추정)', 18], ['스타벅스 크리스마스 케이크 후기 콘텐츠(추정)', 14], ['배스킨라빈스 헤이즐넛프랄린 소개 콘텐츠(추정)', 9]],
    'refs_intro': '이번 주 한국 리포트는 아래 4건의 자료를 참고해 작성되었습니다.',
    'refs': [
      { 'num': 1, 'title': "스타벅스, 크리스마스 케이크 사전 예약 돌입…'헬로키티부터 조선호텔 협업까지'", 'note': '스타벅스 코리아의 크리스마스 케이크(아이스크림 케이크 포함) 사전예약 소식을 다룬 기사.', 'kind': '신제품', 'thumb_url': None},
      { 'num': 2, 'title': "세븐일레븐 관계자 '온화한 날씨로 스무디·아이스크림 발주 늘어'", 'note': '12월 온화한 날씨로 편의점 아이스크림류 발주가 늘고 있다는 소식을 다룬 기사.', 'kind': '뉴스', 'thumb_url': None},
      { 'num': 3, 'title': "배스킨라빈스, 12월 이달의 맛 '길리안 헤이즐넛 프랄린' 출시", 'note': '길리안과 협업한 12월 이달의 맛 신제품 출시 소식을 다룬 기사.', 'kind': '뉴스', 'thumb_url': None},
      { 'num': 4, 'title': "한국발 '3D 프루트 아이스', 포토제닉 비주얼로 일본서 확산", 'note': '입체적인 과일 모양 한국산 아이스크림이 해외에서도 화제를 모은다는 소식을 다룬 기사.', 'kind': '바이럴', 'thumb_url': None}
    ]},
  { 'key': 'us',
    'name': '미국',
    'flavor': '페퍼민트',
    'soft': '#F3E3D8',
    'mid': '#D9A26B',
    'deep': '#A66A1C',
    'headline': "페퍼민트·솔티카라멜이 이끈 미국 홀리데이 아이스크림 경쟁",
    'summary_paragraphs': [
      "이번 주 미국 아이스크림 시장은 콜드스톤 크리머리와 데어리퀸의 홀리데이 메뉴 경쟁으로 뜨거웠다. 콜드스톤은 솔티카라멜 브라우니 아이스크림에 쿠키도우·브라우니·카라멜을 더한 '솔티카라멜 브루키'와 화이트초콜릿·간나슈 베이스에 홀리데이 오레오를 올린 '페퍼민트 초코 스월'을 내년 1월 5일까지 선보인다. 데어리퀸은 허쉬 미니키세스를 올린 신메뉴 '피넛버터 블라썸 블리자드'와 돌아온 '페퍼민트 바크 블리자드'로 구성된 홀리데이 쿠키 스왑 컬렉션을 내년 1월 3일까지 운영 중이다.",
      "프리미엄 아이스크림 브랜드 제니스는 데이츠·토피 캐러멜을 활용한 '스티키 토피 푸딩'을 홀리데이 라인업의 대표 맛으로 내세웠다. SNS에서는 지난여름 시작된 '크루아상 아이스크림' 해킹이 연말까지 이어지며 이번엔 코스트코의 인기 크루아상을 활용한 버전으로까지 번졌다. 업계 전반적으로 페퍼민트·생강빵·카라멜 등 연말 분위기의 한정판이 동시다발적으로 쏟아지며 겨울 디저트 경쟁이 한층 뜨거워지는 모습이다."
    ],
    'flavor_bars': [['페퍼민트', 6], ['솔티카라멜', 4], ['땅콩버터', 3], ['스티키토피', 2], ['진저브레드', 2]],
    'pack_bars': [['블리자드 컵', 4], ['크리에이션', 3], ['파인트', 3], ['크루아상 샌드', 2], ['케이크', 1]],
    'content_bars': [['크루아상 아이스크림 챌린지(누적)', 680], ['코스트코 크루아상 아이스크림 후기 확산(추정)', 95], ['콜드스톤 홀리데이 메뉴 소개 콘텐츠(추정)', 42]],
    'refs_intro': '이번 주 미국 리포트는 아래 해외 매체 5건을 참고해 작성되었습니다.',
    'refs': [
      { 'num': 1, 'title': "Cold Stone Creamery's New Holiday Menu Focuses On Two Flavors", 'note': '솔티카라멜 브루키·페퍼민트 초코 스월 홀리데이 메뉴 출시 소식.', 'kind': '신제품', 'thumb_url': None},
      { 'num': 2, 'title': 'Dairy Queen Blizzard of the Month 2026: Every Flavour', 'note': '피넛버터 블라썸 블리자드 등 홀리데이 쿠키 스왑 컬렉션 소식.', 'kind': '신제품', 'thumb_url': None},
      { 'num': 3, 'title': "Jeni's Splendid Ice Creams Unveils New Seasonal Holiday Flavour", 'note': "스티키 토피 푸딩 홀리데이 한정 맛 출시 소식.", 'kind': '신제품', 'thumb_url': None},
      { 'num': 4, 'title': "One Of Costco's Best-Selling Bakery Items Is Getting A Viral Ice Cream Makeover", 'note': '크루아상 아이스크림 해킹이 코스트코 버전으로 확산된 소식.', 'kind': '바이럴', 'thumb_url': None},
      { 'num': 5, 'title': 'Festive Frozen Desserts', 'note': '연말 한정판 아이스크림 경쟁을 다룬 트렌드 기사.', 'kind': '뉴스', 'thumb_url': None}
    ]},
  { 'key': 'jp',
    'name': '일본',
    'flavor': '딸기',
    'soft': '#FCEAF0',
    'mid': '#F6A9BE',
    'deep': '#C85476',
    'headline': "딸기·화이트초코 신상 러시, 돈베이 아이스까지 화제",
    'summary_paragraphs': [
      "12월 둘째 주 일본 아이스크림 시장은 하겐다즈의 겨울 한정 '쥬왓토 이치고'를 시작으로 움직였다. 완숙 딸기 아이스에 진한 딸기 소스를 겹친 브랜드 사상 첫 구조의 미니컵으로, 12월 8일 발매됐다. 같은 날 세븐일레븐은 마카롱 아이스 시리즈 첫 화이트초코 맛을 전국에 선보이며 겨울 신상 러시에 합류했다.",
      "세븐일레븐은 인기 과자를 재해석한 '초코 마시멜로' 아이스를 12월 22일부터 순차 출시한다고 예고해 다음 신상에 대한 기대를 높였다. 가장 눈에 띈 화제는 닛신의 돈베이 유부를 모티브로 한 가쓰오다시 향 바닐라 아이스였다. 지난여름 SNS 투표에서 1700건 넘는 댓글과 4만 8천 개 넘는 좋아요를 받은 아이디어가 실제 상품으로 완성돼 12월 8일 세븐일레븐에서 발매되며 SNS에서 다시 화제를 모았다."
    ],
    'flavor_bars': [['딸기', 3], ['초코', 3], ['바닐라', 2], ['화이트초코', 2], ['유부풍', 1]],
    'pack_bars': [['미니컵', 2], ['마카롱', 2], ['바 아이스', 1], ['콜라보 패키지', 1], ['샌드', 1]],
    'content_bars': [['닛신 돈베이 아이스 SNS 투표 화제(원 게시물)', 5], ['하겐다즈 쥬왓토 이치고 소개 콘텐츠 확산(추정)', 15], ['세븐일레븐 마카롱 아이스 신상 소개 콘텐츠(추정)', 10]],
    'refs_intro': '이번 주 일본 리포트는 아래 매체 4건을 참고해 작성되었습니다.',
    'refs': [
      { 'num': 1, 'title': 'ハーゲンダッツ ミニカップ じゅわっと苺', 'note': '하겐다즈 겨울 한정 딸기 미니컵 신제품 출시 소식을 다룬 기사.', 'kind': '신제품', 'thumb_url': None},
      { 'num': 2, 'title': '新作コンビニアイス特集(ハーゲンダッツ・ゴディバほか)', 'note': '세븐일레븐 마카롱 아이스 화이트초코 등 겨울 신상을 종합한 기사.', 'kind': '신제품', 'thumb_url': None},
      { 'num': 3, 'title': 'セブン‑イレブン、冬の新作アイス情報', 'note': '초코 마시멜로 아이스 12월 22일 출시 예고를 다룬 기사.', 'kind': '뉴스', 'thumb_url': None},
      { 'num': 4, 'title': '日清どん兵衛「おあげ風アイス」誕生', 'note': 'SNS 투표로 상품화된 돈베이 아이스의 바이럴 확산을 다룬 기사.', 'kind': '바이럴', 'thumb_url': None}
    ]}
]
OVERVIEW = {
  'highlights': [
    ('#6B4226', "스타벅스 코리아, 하겐다즈와 협업한 크리스마스 아이스크림 케이크 예약 돌입"),
    ('#A66A1C', "콜드스톤·데어리퀸이 솔티카라멜·페퍼민트 라인업으로 미국 홀리데이 시즌 공략"),
    ('#C85476', "하겐다즈 '쥬왓토 이치고'·세븐일레븐 마카롱 화이트초코 등 일본 겨울 신상 러시")
  ],
  'table_rows': [
    ('한국', '초코', '1', '1', '초코', '#EFDDD0'),
    ('미국', '페퍼민트', '3', '1', '페퍼민트', '#F3E3D8'),
    ('일본', '딸기', '2', '1', '딸기', '#FCEAF0')
  ],
  'analysis': "이번 주는 세 시장 모두 연말 시즌 한정 메뉴와 협업 마케팅이 두드러졌다. 한국은 스타벅스와 하겐다즈의 크리스마스 아이스크림 케이크 협업이 가장 큰 화제였고, 배스킨라빈스의 길리안 헤이즐넛 프랄린도 출시 2주차에도 인기를 이어갔다. 미국은 콜드스톤과 데어리퀸이 각각 솔티카라멜·페퍼민트 계열 홀리데이 메뉴로 정면 경쟁에 나섰으며, 지난여름 시작된 크루아상 아이스크림 챌린지가 코스트코 버전으로 확장되며 바이럴 생명력을 이어갔다. 일본은 하겐다즈의 첫 구조 미니컵 '쥬왓토 이치고'와 세븐일레븐의 화이트초코 마카롱 아이스가 신상 러시를 이끌었고, 닛신 돈베이의 유부풍 아이스가 SNS 투표로 실제 상품화되며 가장 이색적인 바이럴 사례로 꼽혔다. 브랜드 언급 지수는 세븐일레븐이 4건으로 가장 활발했고, 배스킨라빈스는 전주 대비 언급이 줄며 하락세를 보였다. 전반적으로 12월 둘째 주는 완전히 새로운 바이럴보다는 홀리데이 시즌에 맞춘 한정판 경쟁과 SNS 발 아이디어의 상품화가 두드러진 한 주였다."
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
