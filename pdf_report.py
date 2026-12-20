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

REPORT_DATE = "2026.12.20"
REPORT_RANGE = "2026.12.14 - 12.20"
OUT_PDF = "docs/reports/2026-12-20-ice-cream-trends.pdf"
COUNTRIES = [
  { 'key': 'kr',
    'name': '한국',
    'flavor': '초코',
    'soft': '#EFDDD0',
    'mid': '#C89173',
    'deep': '#6B4226',
    'headline': "스타벅스X하겐다즈 쿠키크럼블 케이크로 연말 시즌 공략",
    'summary_paragraphs': [
      "이번 주 한국 아이스크림 시장은 스타벅스가 한국하겐다즈와 협업한 겨울 한정 '쿠키 크럼블 아이스크림 케이크'로 움직였다. 진저브레드 콘셉트에 한정판 보냉백을 더한 이번 제품은 온라인 스토어에서 판매되며 연말 선물·모임 수요를 겨냥했다. 같은 기간 배스킨라빈스는 12월 이달의 맛으로 '초콜릿 쿠키 스모어'를 내놓으며 겨울 초콜릿 디저트 라인을 강화했다.",
      "편의점·마트 채널에서는 CU가 아이스크림 200여종을 대상으로 1+1·2+1 할인전을 벌였고, 이마트24는 주말 집콕족을 겨냥해 홈타입 아이스크림 반값 행사와 겨울 제철 체리를 쓴 프리미엄 컵 아이스크림을 내놓았다. 빙그레는 유화제·증점제·색소를 뺀 무첨가 프리미엄 '클린라벨' 아이스크림 2종을 선보이며 건강 지향 소비를 공략했다. SNS에서는 한국발 '3D 프루트 아이스'가 일본 편의점까지 품절 행렬을 일으키며 K-디저트의 화제성을 다시 한번 보여줬다."
    ],
    'flavor_bars': [['초코', 4], ['딸기', 2], ['바닐라', 2], ['커피', 1], ['망고', 1]],
    'pack_bars': [['케이크', 2], ['바', 2], ['컵', 2], ['콘', 1], ['파르페', 1]],
    'content_bars': [['3D 프루트 아이스 日 확산 콘텐츠(추정)', 1000], ['스타벅스X하겐다즈 케이크 후기 콘텐츠(추정)', 15], ['CU 겨울 할인전 공유 콘텐츠(추정)', 8]],
    'refs_intro': '이번 주 한국 리포트는 아래 7건의 자료를 참고해 작성되었습니다.',
    'refs': [
      { 'num': 1, 'title': "스타벅스, 크리스마스 케이크 사전 예약 돌입…'헬로키티부터 조선호텔 협업까지'", 'note': "진저브레드 콘셉트의 아이스크림 케이크에 한정판 보냉백을 더해 연말 선물·모임 수요를 겨냥했다.", 'kind': '신제품', 'thumb_url': None},
      { 'num': 2, 'title': "스타벅스X하겐다즈 콜라보 아이스크림 케이크가 이틀 만에 완판된 이유", 'note': "매년 이어지는 협업 홍보 영상에서 '보냉백이 예쁘다'는 반응이 쏟아지며 케이크 자체보다 굿즈가 더 주목받았다.", 'kind': '광고', 'thumb_url': None},
      { 'num': 3, 'title': "배스킨라빈스 12월 이달의 맛 소식", 'note': "마시멜로와 초콜릿 쿠키를 섞은 스모어 콘셉트로 겨울 디저트 수요를 겨냥했다.", 'kind': '신제품', 'thumb_url': None},
      { 'num': 4, 'title': "핫팩은 안 팔리는데…12월 되자 역대 최고 매출 찍은 편의점 '뜻밖의 상품'", 'note': "포근한 겨울 날씨 속에 아이스크림 200여종 할인전을 열었고, 1+1이 40여종, 2+1이 130여종에 달한다.", 'kind': '뉴스', 'thumb_url': None},
      { 'num': 5, 'title': "주말에 더 잘 팔린다… 이곳에서 홈타입 아이스크림을 반값에 판매합니다", 'note': "주말 한정으로 홈타입 아이스크림을 반값에 팔고, 제철 체리를 쓴 프리미엄 컵 아이스크림은 2개 구매 시 1개를 더 준다.", 'kind': '뉴스', 'thumb_url': None},
      { 'num': 6, 'title': "한국발 '3D 프루트 아이스', 일본서 화제", 'note': "틱톡 조회수 1,000만회를 넘기며 화제가 된 입체 과일 모양 아이스가 일본 편의점에서도 품절을 반복하고 있다.", 'kind': '바이럴', 'thumb_url': None},
      { 'num': 7, 'title': "빙그레, 원재료 간소화한 프리미엄 '클린라벨' 출시", 'note': "유화제·증점제·색소를 빼고 원재료를 간소화한 커피·화이트 마카다미아 맛으로 건강 지향 소비자를 겨냥했다.", 'kind': '신제품', 'thumb_url': None},
    ],
  },
  { 'key': 'us',
    'name': '미국',
    'flavor': '피스타치오',
    'soft': '#EFF3DE',
    'mid': '#B7CE8C',
    'deep': '#7E9A4E',
    'headline': "두바이 초콜릿發 피스타치오 열풍, 미국 아이스크림 매대 점령",
    'summary_paragraphs': [
      "이번 주 미국 아이스크림 시장은 두바이 스타일 초콜릿이 불러온 피스타치오 열풍이 주도했다. 코스트코는 'Afters'의 두바이 초콜릿 아이스크림 바 품절 행렬을 이어갔는데, 피스타치오 크림과 카다이프를 채운 제품이 1박스 18달러에도 불티나게 팔리고 있다. 트레이더조도 3.99달러의 저렴한 자체 두바이 초콜릿 바를 내놓으며 틱톡발 디저트 트렌드에 합류했다.",
      "전통 브랜드들은 홀리데이 시즌 메뉴로 맞불을 놓았다. 하겐다즈는 프로즌 페퍼민트 핫초콜릿을 새로 더해 홀리데이 '페퍼민트 바크' 라인업을 복귀시켰고, 데어리퀸은 12월 블리자드로 축제 스프링클을 더한 '프로스티드 슈가쿠키'를 내세우며 민트 맛 '캔디케인 칠'도 함께 부활시켰다. 한편 SNS에서는 달콤한 아이스크림을 버터에 적셔 짭짤하게 즐기는 '스웨이보리(sweet+savory)' 소프트서브 트렌드가 빠르게 퍼지고 있으며, 벤앤제리스는 스트로베이 쇼트케이크 등 선데이 콘셉트 신메뉴 3종을 공개했다."
    ],
    'flavor_bars': [['피스타치오', 3], ['초코', 3], ['페퍼민트', 2], ['쿠키', 2], ['커피', 1]],
    'pack_bars': [['바', 2], ['파인트', 2], ['블리자드컵', 1], ['소프트서브', 1], ['선데이', 1]],
    'content_bars': [['두바이초콜릿 아이스크림 리뷰 콘텐츠(추정)', 35], ['스웨이보리 소프트서브 바이럴 콘텐츠(추정)', 22], ['데어리퀸 블리자드 언박싱 콘텐츠(추정)', 12]],
    'refs_intro': '이번 주 미국 리포트는 아래 6건의 자료를 참고해 작성되었습니다.',
    'refs': [
      { 'num': 1, 'title': "Costco Dubai Chocolate Ice Cream Bar 관련 보도", 'note': "피스타치오 크림과 카다이프를 채운 두바이 스타일 초콜릿이 아이스크림 바로 변신해 1박스 18달러에도 품절을 반복한다.", 'kind': '신제품', 'thumb_url': None},
      { 'num': 2, 'title': "Trader Joe's Dubai Chocolate Bar 관련 보도", 'note': "3.99달러의 저렴한 가격으로 두바이 초콜릿 바를 내놓으며 틱톡발 디저트 트렌드에 올라탔다.", 'kind': '뉴스', 'thumb_url': None},
      { 'num': 3, 'title': "Peppermint Bark Lineup Returns to Häagen-Dazs Shops", 'note': "프로즌 페퍼민트 핫초콜릿을 새로 더하고 인기 시즌 메뉴 3종을 함께 복귀시켰다.", 'kind': '신제품', 'thumb_url': None},
      { 'num': 4, 'title': "Dairy Queen Debuts Frosted Sugar Cookie Blizzard", 'note': "축제 스프링클과 아이싱을 더한 슈가쿠키 블리자드를 선보이며 민트 맛 '캔디케인 칠'도 함께 부활시켰다.", 'kind': '신제품', 'thumb_url': None},
      { 'num': 5, 'title': "Hold the Cone: Buttery Soft Serve 'Swavory' Flavors Go Viral", 'note': "달콤한 아이스크림을 버터에 적셔 짭짤하게 즐기는 '스웨이보리' 소프트서브가 SNS에서 빠르게 퍼지고 있다.", 'kind': '바이럴', 'thumb_url': None},
      { 'num': 6, 'title': "Ben & Jerry's Has 3 New Ice Cream Flavors", 'note': "스트로베이 쇼트케이크, PB 블론디 베스티, 모카무드파이 등 선데이 콘셉트 3종을 새로 선보였다.", 'kind': '뉴스', 'thumb_url': None},
    ],
  },
  { 'key': 'jp',
    'name': '일본',
    'flavor': '딸기',
    'soft': '#FCEAF0',
    'mid': '#F6A9BE',
    'deep': '#C85476',
    'headline': "하겐다즈 '주와토 이치고'로 딸기 시즌 개막, 3D 프루트 아이스 품절 행렬",
    'summary_paragraphs': [
      "이번 주 일본 아이스크림 시장은 하겐다즈의 겨울 한정 '주와토 이치고'가 딸기 시즌을 열었다. 완숙 딸기의 과육감을 살린 아이스크림에 진한 딸기 소스를 겹친 하겐다즈 사상 첫 구조의 제품으로, 12월 8일부터 497엔대에 판매되고 있다. 세븐일레븐은 화이트 생초콜릿 소스를 더한 마카롱 아이스 첫 화이트초코 맛을 전국 순차 출시했고, 12월 22일에는 인기 과자를 아이스화한 '초코 마시멜로'도 예고했다.",
      "편의점 채널에서는 패밀리마트가 가토쇼콜라를 얼린 듯한 진한 초콜릿 바 아이스를 한정 수량으로 약 4년 만에 부활시켰다. 마케팅 측면에서는 하겐다즈가 샵 폐점 13년 만에 새로운 고객 접점을 마련하고자 첫 비디오 팟캐스트를 공개했고, 12월 15일 공개된 1화에는 배우 기타가와 케이코가 출연했다. SNS에서는 한국발 '3D 프루트 아이스'가 실물 과일 같은 입체감과 색 그라데이션으로 화제를 모으며 인근 편의점마다 품절을 반복하고 있다."
    ],
    'flavor_bars': [['딸기', 3], ['초코', 2], ['커피', 1], ['망고', 1], ['복숭아', 1]],
    'pack_bars': [['컵', 2], ['바', 2], ['모나카', 1], ['마카롱', 1]],
    'content_bars': [['3D프루트아이스 日 SNS 화제 콘텐츠(추정)', 40], ['세븐일레븐 마카롱아이스 리뷰 콘텐츠(추정)', 14], ['하겐다즈 팟캐스트 공개 콘텐츠(추정)', 9]],
    'refs_intro': '이번 주 일본 리포트는 아래 6건의 자료를 참고해 작성되었습니다.',
    'refs': [
      { 'num': 1, 'title': "ハーゲンダッツ「じゅわっと苺」発売", 'note': "완숙 딸기의 과육감을 살린 아이스크림에 진한 딸기 소스를 겹친 하겐다즈 사상 첫 구조의 제품이다.", 'kind': '신제품', 'thumb_url': None},
      { 'num': 2, 'title': "セブン‑イレブン マカロンアイス ホワイトチョコ味", 'note': "화이트 생초콜릿 소스를 더한 마카롱 아이스가 12월 8일부터 전국 순차 출시됐다.", 'kind': '신제품', 'thumb_url': None},
      { 'num': 3, 'title': "セブン‑イレブン「チョコっとマシュマロ」アイス予告", 'note': "인기 과자를 아이스크림으로 재해석한 신제품을 예고했고, 디저트 전문점과의 협업 아이스도 비슷한 시기 선보인다.", 'kind': '신제품', 'thumb_url': None},
      { 'num': 4, 'title': "新作コンビニアイス特集(ファミリーマート「濃密ガトーショコラ」)", 'note': "가토쇼콜라를 얼린 듯한 진한 초콜릿 바 아이스가 한정 수량으로 약 4년 만에 돌아왔다.", 'kind': '신제품', 'thumb_url': None},
      { 'num': 5, 'title': "ハーゲンダッツ、初のビデオPodcast配信", 'note': "샵 폐점 13년 만에 새로운 고객 접점을 마련하는 시도로, 12월 15일 공개된 1화에는 기타가와 케이코가 출연했다.", 'kind': '광고', 'thumb_url': None},
      { 'num': 6, 'title': "韓国発「3Dフルーツアイス」特集", 'note': "실물 과일 같은 입체감과 색 그라데이션이 SNS에서 화제가 되며 인근 편의점마다 품절이 이어지고 있다.", 'kind': '바이럴', 'thumb_url': None},
    ],
  },
]
OVERVIEW = {
  'highlights': [
    ('#6B4226', "한국: 스타벅스X하겐다즈 쿠키크럼블 케이크가 연말 선물 수요를 겨냥하며 완판 행렬을 이어감"),
    ('#7E9A4E', "미국: 두바이 초콜릿發 피스타치오 아이스크림이 코스트코·트레이더조까지 번지며 매대를 점령"),
    ('#C85476', "일본: 하겐다즈 '주와토 이치고'가 딸기 시즌을 열고 3D 프루트 아이스는 품절 행렬 지속"),
  ],
  'table_rows': [
    ("한국", "초코", "3", "1", "초코", "#EFDDD0"),
    ("미국", "피스타치오", "3", "1", "피스타치오", "#EFF3DE"),
    ("일본", "딸기", "4", "1", "딸기", "#FCEAF0"),
  ],
  'analysis': "이번 주 한국·미국·일본 세 시장 모두 연말 시즌 한정 메뉴와 협업 마케팅이 아이스크림 소비를 이끌었다. 한국은 스타벅스X하겐다즈 쿠키크럼블 케이크와 배스킨라빈스 이달의 맛이 초콜릿 디저트 수요를 자극했고, 편의점·마트는 대규모 할인전으로 맞불을 놓았다. 미국은 중동발 두바이 초콜릿 트렌드가 피스타치오 아이스크림 바로 번지며 코스트코·트레이더조 매대를 점령했고, 하겐다즈·데어리퀸은 전통적인 홀리데이 메뉴로 맞섰다. 일본은 하겐다즈가 딸기 시즌 한정 상품으로 선공했고, 세븐일레븐·패밀리마트가 신상 경쟁에 가세했다. 세 시장 공통적으로 한국발 '3D 프루트 아이스'가 국경을 넘어 화제성을 이어가며 K-디저트의 글로벌 확산력을 보여줬다. 다만 온화한 겨울 날씨가 계속되면서 계절 메뉴보다 상시 판매 품목의 수요가 상대적으로 꾸준한 점도 눈에 띈다.",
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
info_rows = [("리포트","주간 아이스크림 트렌드"), ("기간",REPORT_RANGE), ("발행일",f"{REPORT_DATE} (일)"), ("작성","Scoop Report 자동 리서치")]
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
