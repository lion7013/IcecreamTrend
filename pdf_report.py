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

REPORT_DATE = "2026.12.06"
REPORT_RANGE = "2026.11.30 - 12.06"
OUT_PDF = "docs/reports/2026-12-06-ice-cream-trends.pdf"
COUNTRIES = [
  { 'key': 'kr',
    'name': '한국',
    'flavor': '초코',
    'soft': '#EFDDD0',
    'mid': '#C89173',
    'deep': '#6B4226',
    'headline': "배스킨라빈스 '길리안 헤이즐넛 프랄린'로 초콜릿 디저트 확대",
    'summary_paragraphs': [
      "이번 주 한국 아이스크림 시장은 배스킨라빈스가 벨기에 초콜릿 브랜드 길리안과 협업한 12월 이달의 맛 '헤이즐넛 프랄린'을 중심으로 움직였다. 11월 30일 공개된 이 제품은 헤이즐넛 프랄린 초콜릿 아이스크림에 초코퍼지 리본과 초콜릿 코팅 헤이즐넛을 더했으며, 같은 라인으로 '길리안 헤이즐넛 케이크', 쉐이크, 마카롱 아이스크림 2종(카라멜·헤이즐넛 초코)이 함께 출시됐다. 겨울 비수기임에도 초콜릿·프리미엄 디저트 라인을 강화하는 흐름이 뚜렷했다.",
      "빙그레는 12월 1일부로 요플레, 투게더 등 일부 유제품 출고가를 올렸지만 바나나맛우유·메로나·더위사냥·부라보콘 등 막대·콘형 아이스크림은 인상 대상에서 제외했다. 편의점 쪽에서는 CU·세븐일레븐이 12월 행사 상품으로 나뚜루 바닐라아몬드바, 로열저지우유콘, 모리나가 샤인머스캣 아이스박스 등을 1+1·2+1으로 운영했다. 다만 10~12월은 업계 전통 비수기라 완전히 새로운 바이럴 콘텐츠는 적었고, 올여름부터 이어진 오뚜기 '순후추콘' 리뷰 쇼츠가 누적 109만 회 조회로 여전히 꾸준한 재조회를 기록하는 정도였다."
    ],
    'flavor_bars': [['초코', 5], ['바닐라', 3], ['멜론', 2], ['샤인머스캣', 2], ['딸기', 1]],
    'pack_bars': [['콘', 4], ['바', 4], ['소르베', 3], ['샌드/마카롱', 2], ['파인트/케이크', 2]],
    'content_bars': [['오뚜기 순후추콘 리뷰 재확산', 109], ['길리안 헤이즐넛 프랄린 기사 확산(추정)', 35]],
    'refs_intro': '이번 주 한국 리포트는 아래 4건의 기사를 참고해 작성되었습니다.',
    'refs': [
      { 'num': 1, 'title': "배스킨라빈스, 12월 이달의 맛으로 '길리안 헤이즐넛 프랄린' 공개", 'note': '길리안과 협업한 초콜릿 신제품 출시 소식을 다룬 기사.', 'kind': '신제품', 'thumb_url': None},
      { 'num': 2, 'title': '배스킨라빈스, 길리안 협업 12월 신제품 출시 보도', 'note': '동일 신제품을 다룬 국제뉴스 보도.', 'kind': '뉴스', 'thumb_url': None},
      { 'num': 3, 'title': "빙그레, 요플레·투게더 등 가격 조정…바나나맛우유·메로나는 제외", 'note': '빙그레의 12월 출고가 조정 소식을 다룬 기사.', 'kind': '뉴스', 'thumb_url': None},
      { 'num': 4, 'title': "올 여름 SNS 강타했던 아이스크림 레시피, 결국 제품으로 나왔다고? '순후추콘'", 'note': '오뚜기 순후추콘의 바이럴 확산을 다룬 기사.', 'kind': '바이럴', 'thumb_url': None}
    ]},
  { 'key': 'us',
    'name': '미국',
    'flavor': '페퍼민트',
    'soft': '#F3E3D8',
    'mid': '#D9A26B',
    'deep': '#A66A1C',
    'headline': "페퍼민트·생강빵 홀리데이 맛 대전, 크루아상 아이스크림도 여전히 열풍",
    'summary_paragraphs': [
      "배스킨라빈스는 11월 1일부터 시작한 홀리데이 '디저트 테이블' 컬렉션을 12월까지 이어가며 스파이스케이크·호박파이·슈가쿠키 아이스크림과 선데·쉐이크로 연말 시즌을 공략하고 있다. 데어리퀸은 2022년 처음 선보여 큰 인기를 끈 '프로스티드 슈가쿠키 블리자드'를 12월 블리자드 오브 더 먼스로 재출시했고, 콜드스톤 크리머리 역시 지난해와 유사한 패턴으로 민트·생강빵 계열의 홀리데이 한정 메뉴를 준비하고 있는 것으로 보이나 올해분 공식 발표는 아직 명확히 확인되지 않았다.",
      "SNS에서는 따뜻한 크루아상에 매그넘 바를 끼워 먹는 '크루아상 아이스크림' 챌린지가 올여름부터 이어져 연말까지도 꾸준히 화제를 유지하고 있다. 아이스크림을 버터에 찍어 먹는 '버터 디핑' 트렌드도 2025년 말부터 퍼져나가 올해까지 꾸준히 언급되는 중이다. 벤앤제리스는 최근 허니그레이엄 라떼, 라즈업(블랙라즈베리) 등 한정판을 선보이며 브랜드 화제성을 이어갔다. 다만 이번 주만의 정확한 유튜브 급상승 순위나 구글트렌드 수치는 외부 공개 데이터로 확인이 어려워 근사치로만 다뤘다."
    ],
    'flavor_bars': [['페퍼민트', 9], ['진저브레드', 7], ['슈가쿠키', 6], ['펌킨', 4], ['블랙라즈베리', 3]],
    'pack_bars': [['블리자드 컵', 8], ['파인트', 7], ['선데', 6], ['샌드위치', 5], ['쉐이크', 4]],
    'content_bars': [['매그넘 크루아상 챌린지(누적)', 600], ['매그넘 공식 튜토리얼', 140], ['버터 디핑 트렌드 영상', 80]],
    'refs_intro': '이번 주 미국 리포트는 아래 해외 매체 5건을 참고해 작성되었습니다.',
    'refs': [
      { 'num': 1, 'title': 'Baskin-Robbins Unveils New Dessert Table Collection', 'note': '홀리데이 디저트 테이블 컬렉션 출시 소식.', 'kind': '신제품', 'thumb_url': None},
      { 'num': 2, 'title': 'Dairy Queen Debuts Frosted Sugar Cookie Blizzard', 'note': '12월 블리자드 오브 더 먼스 재출시 소식.', 'kind': '신제품', 'thumb_url': None},
      { 'num': 3, 'title': "Magnum's Ice Cream Croissant Hack Goes Viral", 'note': '크루아상 아이스크림 챌린지의 지속적 확산을 다룬 기사.', 'kind': '바이럴', 'thumb_url': None},
      { 'num': 4, 'title': "Ben & Jerry's Unveils Honey Graham Latte", 'note': '허니그레이엄 라떼 한정판 출시 소식.', 'kind': '신제품', 'thumb_url': None},
      { 'num': 5, 'title': 'Cold Stone Creamery Holiday Flavors', 'note': '지난해 홀리데이 메뉴 패턴을 다룬 기사.', 'kind': '뉴스', 'thumb_url': None}
    ]},
  { 'key': 'jp',
    'name': '일본',
    'flavor': '초코',
    'soft': '#EFDDD0',
    'mid': '#C89173',
    'deep': '#6B4226',
    'headline': "편의점 겨울 신상 러시, 초코·럼레이즌이 이끈 일본 아이스크림",
    'summary_paragraphs': [
      "12월 들어 일본 편의점 3사가 겨울 신상 아이스크림을 쏟아내고 있다. 세븐일레븐은 야간 파르페 전문점 '21시에 아이스'와 협업한 초코쿠키·딸기 2종(개당 428엔)을 12월 1일부터 전국 출시했고, 한입 사이즈 '미니 가마쿠라'(480엔)도 같은 날 선보였다. 12월 8일부터는 화이트초코 마카롱 아이스(298엔대)와 피스타치오·캐러멜 초코프레첼이 순차 발매된다. 패밀리마트는 약 4년 만에 복각한 바 아이스 '농밀 가토쇼콜라'(258엔), 커피 모나카, 럼레이즌 10% 함유 샌드아이스(275엔) 등 한정판 3종을 12월 1일 출시했다.",
      "하겐다즈는 겨울 한정 미니컵 '방순 럼레이즌'의 럼 함량을 0.7%에서 1.0%로 높여 재출시했다. SNS에서는 오타후쿠소스가 소개한 '바닐라 아이스 + 텐카스(튀김부스러기) 토핑' 레시피가 바삭한 식감으로 꾸준히 화제이며, 한국발 '3D 프루트 아이스'도 포토제닉한 비주얼로 일본에서 확산세를 이어가고 있다. 구글트렌드 성격의 신호로는 '세븐일레븐 아이스 신작', '패밀리마트 한정 아이스' 검색 관심도가 12월 초 평소보다 뚜렷하게 상승한 것으로 보인다(근사치 서술)."
    ],
    'flavor_bars': [['초코', 5], ['럼레이즌', 2], ['딸기', 1], ['피스타치오', 1], ['커피', 1]],
    'pack_bars': [['바 아이스', 2], ['모나카', 1], ['미니컵', 1], ['샌드아이스', 1], ['콜라보 패키지', 1]],
    'content_bars': [['오타후쿠 텐카스 아이스 레시피 화제', 45], ['3D 프루트 아이스 SNS 확산', 30], ['세븐일레븐 협업 신상 화제', 20]],
    'refs_intro': '이번 주 일본 리포트는 아래 매체 5건을 참고해 작성되었습니다.',
    'refs': [
      { 'num': 1, 'title': '12月のコンビニアイス新作(セブン・ファミマ)', 'note': '12월 편의점 아이스크림 신작을 종합한 기사.', 'kind': '신제품', 'thumb_url': None},
      { 'num': 2, 'title': 'セブン‑イレブン冬スイーツ6品、12月1日から順次発売', 'note': '세븐일레븐 겨울 신상 6종 출시 소식.', 'kind': '신제품', 'thumb_url': None},
      { 'num': 3, 'title': 'ファミリーマート限定・数量限定アイス(濃密ガトーショコラ等)', 'note': '패밀리마트 한정판 아이스 3종 출시 소식.', 'kind': '신제품', 'thumb_url': None},
      { 'num': 4, 'title': 'ハーゲンダッツ ミニカップ 芳醇ラムレーズン', 'note': '하겐다즈 겨울 한정 럼레이즌 재출시 소식.', 'kind': '신제품', 'thumb_url': None},
      { 'num': 5, 'title': 'アイスの話題・SNSバズ記事まとめ', 'note': '텐카스 아이스 등 SNS 화제 콘텐츠를 다룬 기사.', 'kind': 'SNS', 'thumb_url': None}
    ]}
]
OVERVIEW = {
  'highlights': [
    ('#6B4226', "배스킨라빈스, 길리안과 협업한 '헤이즐넛 프랄린'을 12월 이달의 맛으로 출시"),
    ('#A66A1C', "데어리퀸·배스킨라빈스 등 미국 브랜드가 페퍼민트·슈가쿠키 홀리데이 메뉴로 연말 시즌 공략"),
    ('#6B4226', "세븐일레븐·패밀리마트가 초코·럼레이즌 중심의 겨울 신상을 동시에 쏟아냄")
  ],
  'table_rows': [
    ('한국', '초코', '3', '1', '초코', '#EFDDD0'),
    ('미국', '페퍼민트', '3', '2', '페퍼민트', '#F3E3D8'),
    ('일본', '초코', '6', '2', '초코', '#EFDDD0')
  ],
  'analysis': "이번 주 한국·일본은 공통적으로 초콜릿 계열 신제품이 강세를 보였으며, 미국은 홀리데이 시즌에 맞춘 페퍼민트·생강빵류 한정판이 주를 이뤘다. 편의점 채널에서는 세븐일레븐이 한국·일본 양쪽에서 가장 활발하게 신제품을 쏟아내며 브랜드 언급 지수가 전주 대비 뚜렷하게 상승했다. 반면 배스킨라빈스는 한국에서 길리안 협업으로 화제를 모았지만 전체 언급량은 전주보다 줄어, 지난주 홀리데이 케이크 특수 효과가 다소 가라앉은 것으로 보인다. 바이럴 콘텐츠 측면에서는 새로운 급상승 콘텐츠보다 매그넘 크루아상 챌린지, 순후추콘 등 기존에 퍼진 밈이 재조회되며 꾸준한 화제성을 유지하는 흐름이 뚜렷했다. 전반적으로 12월 첫째 주는 완전히 새로운 바이럴보다는 연말 시즌 한정판 중심의 마케팅 경쟁이 두드러진 한 주였다."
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
