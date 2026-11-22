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

REPORT_DATE = "2026.11.22"
REPORT_RANGE = "2026.11.16 - 11.22"
OUT_PDF = "docs/reports/2026-11-22-ice-cream-trends.pdf"
COUNTRIES = [ { 'key': 'kr',
    'name': '한국',
    'flavor': '딸기',
    'soft': '#FCEAF0',
    'mid': '#F6A9BE',
    'deep': '#C85476',
    'headline': '딸기·망고 터지는 편의점 아이스크림, 품절 대란 이어져',
    'summary_paragraphs': [ "이번 주 한국 아이스크림 시장은 수능이 끝난 직후 분위기를 타고 배스킨라빈스가 주도했다. 11월 이달의 맛 '핑크스푼 "
                            "비긴즈'(딸기·크림치즈)와 '민트 초콜릿칩'을 맞붙인 실시간 투표 '배라왕 시즌3'가 18일부터 사흘간 진행돼 투표자 "
                            "전원에게 사이즈업 쿠폰을 증정했고, 앞서 11일 빼빼로데이에는 과자 브랜드 포키와 협업한 '초코포키해' 아이스크림과 케이크를 "
                            '선보였다.',
                            "SNS 쪽에서는 겉면이 과일 모양인 '프로피셔스 망고' 아이스크림이 망고·복숭아·레몬 세 가지 맛으로 GS25·CU 등 주요 "
                            '편의점에 풀리며 품절 대란을 일으켰다. 개당 4900원으로 가격 부담 지적도 나왔지만 겉껍질이 깨지며 과즙이 터지는 체험형 '
                            '소비가 MZ세대 사이에서 확산됐다. 한편 빙그레는 메로나의 멕시코 대형 유통망 소리아나 입점을 11월 중 추진하며 중남미 '
                            '시장 확대에 나섰다.'],
    'flavor_bars': [['딸기', 9], ['망고', 7], ['민트', 5], ['초코', 4], ['버터', 3]],
    'pack_bars': [['콜라보 패키지', 8], ['미니컵', 6], ['과일형 포장', 5], ['파우치형', 4], ['패밀리 사이즈', 3]],
    'content_bars': [['프로피셔스 망고 SNS 확산', 120], ['배라왕 시즌3 투표 화제', 60]],
    'refs_intro': '이번 주 한국 리포트는 아래 4건의 기사를 참고해 작성되었습니다.',
    'refs': [ { 'num': 1,
                'title': "과즙이 팡팡 터진다…MZ 중심으로 품절 대란 일어난 '아이스크림'",
                'note': "GS25·CU 등에 풀린 '프로피셔스 망고' 품절 현상을 다룬 기사.",
                'kind': '뉴스',
                'thumb_url': None},
              { 'num': 2,
                'title': '배스킨라빈스, K-스낵 콜라보 4종 재출시',
                'note': '포키 등 과자 브랜드와의 콜라보 아이스크림 출시 소식.',
                'kind': '신제품',
                'thumb_url': None},
              { 'num': 3,
                'title': '배스킨라빈스 11월 이달의 맛 · 배라왕 시즌3',
                'note': '핑크스푼 비긴즈 vs 민트초콜릿칩 투표 이벤트 기사.',
                'kind': '광고',
                'thumb_url': None},
              { 'num': 4,
                'title': "빙그레 '메로나', 멕시코 간다…'K-엑스포'서 결실",
                'note': '메로나의 멕시코 소리아나 입점 추진 소식.',
                'kind': '뉴스',
                'thumb_url': None}]},
  { 'key': 'us',
    'name': '미국',
    'flavor': '피스타치오',
    'soft': '#EFF3DE',
    'mid': '#B7CE8C',
    'deep': '#7E9A4E',
    'headline': "피스타치오 아이스크림과 '크루아상 챌린지'로 들썩이는 미국",
    'summary_paragraphs': [ "이번 주 미국에서는 배스킨라빈스가 두바이 초콜릿 트렌드를 반영한 '피스타치오 초콜릿 바'를 11월의 맛으로 선정하며 가장 큰 "
                            "화제를 모았다. 같은 기간 데어리퀸은 허쉬 미니키세스를 더한 '피넛버터 블라섬 블리자드'를 출시해 홀리데이 쿠키 콜렉션에 "
                            "합류했고, 제니스 스플렌디드 아이스크림은 데이트 캐러멜 케이크를 품은 '스티키 토피 푸딩'을 겨울 시즌 한정으로 내놓았다. "
                            '패스트캐주얼 아이스크림 샌드위치 브랜드 팻보이는 페퍼민트·진저브레드맛 신제품을 13개 주 일부 매장에 선보이며 연말 시즌 '
                            "경쟁에 뛰어들었다. 콜드스톤 크리머리는 가을 한정 메뉴 '크럼 앤 겟 잇' 운영을 11월 17일로 마무리하며 다음 시즌을 "
                            '준비하고 있다.',
                            "SNS에서는 매그넘 아이스크림 바를 크루아상 속에 끼워 먹는 '크루아상 아이스크림' 챌린지가 올여름부터 이어져 최고 조회수 "
                            '600만회를 넘기며 여전히 화제다. 매그넘 공식 계정도 "이번 여름의 발명품"이라는 댓글과 자체 튜토리얼 영상으로 트렌드에 '
                            '합류해 140만회 이상의 조회수를 기록했다. 한편 아이스크림에 올리브오일을 뿌려 먹는 토핑법도 꾸준히 확산되는 중이다. 다만 '
                            '이번 주만의 정확한 유튜브 급상승 순위나 구글트렌드 수치는 외부 공개 데이터로 확인이 어려워 근사치로만 다뤘다.'],
    'flavor_bars': [['피스타치오', 13], ['캐러멜', 11], ['페퍼민트', 9], ['피넛버터', 8], ['초콜릿', 7]],
    'pack_bars': [['아이스크림 샌드위치', 10], ['블리자드 컵', 9], ['파인트', 8], ['콘', 6], ['선데', 5]],
    'content_bars': [['매그넘 크루아상 챌린지(최고 영상)', 600], ['매그넘 공식 튜토리얼', 140], ['크리에이터 영상(2위)', 90]],
    'refs_intro': '이번 주 미국 리포트는 아래 해외 매체 7건을 참고해 작성되었습니다.',
    'refs': [ { 'num': 1,
                'title': 'Baskin-Robbins Debuts the Dubai Chocolate Collection',
                'note': '두바이 초콜릿 트렌드를 반영한 11월의 맛 출시 소식.',
                'kind': '신제품',
                'thumb_url': None},
              { 'num': 2,
                'title': 'FatBoy Launches Peppermint & Gingerbread Sandwiches',
                'note': '13개 주 한정 홀리데이 아이스크림 샌드위치 출시.',
                'kind': '신제품',
                'thumb_url': None},
              { 'num': 3,
                'title': "Jeni's Unveils New Seasonal Holiday Flavour",
                'note': "겨울 한정 '스티키 토피 푸딩' 출시 기사.",
                'kind': '신제품',
                'thumb_url': None},
              { 'num': 4,
                'title': 'Dairy Queen Announces New Blizzard',
                'note': '허쉬 협업 피넛버터 블라섬 블리자드 출시.',
                'kind': '신제품',
                'thumb_url': None},
              { 'num': 5,
                'title': "Cold Stone's 2026 Fall Flavors",
                'note': '가을 한정 메뉴 종료 및 다음 시즌 전환 소식.',
                'kind': '뉴스',
                'thumb_url': None},
              { 'num': 6,
                'title': "Magnum's Ice Cream Croissant Hack Goes Viral",
                'note': '크루아상 아이스크림 챌린지 바이럴 확산 기사.',
                'kind': '바이럴',
                'thumb_url': None},
              { 'num': 7,
                'title': "TikTok's Latest Obsession: Olive Oil on Ice Cream",
                'note': '올리브오일 토핑 트렌드를 다룬 기사.',
                'kind': 'SNS',
                'thumb_url': None}]},
  { 'key': 'jp',
    'name': '일본',
    'flavor': '말차',
    'soft': '#E8F0DE',
    'mid': '#A9C98B',
    'deep': '#5B7F3A',
    'headline': '세븐일레븐·하겐다즈 말차 콜라보로 가을 아이스 격전 돌입한 일본',
    'summary_paragraphs': [ "이번 주 일본에서는 세븐일레븐이 롯데와 협업한 '생초코 아이스'와 호지차·팥을 결합한 '쇼차모나카'를 11월17일부터 한정 "
                            "판매하며 가을 시즌 신제품 경쟁에 불을 지폈다. 오는 11월24일에는 세븐일레븐과 하겐다즈가 공동 개발한 '스페셜리테 재패네 "
                            "말차 쇼콜라 타르트'가 출시될 예정으로, 찻잎 함량을 늘린 말차 아이스에 라즈베리 소스와 타르트 쿠키를 더한 것이 특징이다. "
                            '두 브랜드 모두 모나카·최중 형태의 전통 패키징을 앞세워 가을 분위기를 강조하고 있다.',
                            "배스킨라빈스 일본은 이달 초 버터스카치와 토피를 결합한 한정 플레이버를 선보였고, 아카기유업은 9년 만에 '가리코짱' 시리즈 "
                            '신작으로 밤(몽블랑) 맛을 내세워 화제를 모았다. SNS에서는 거대 아이스크림을 활용한 챌린지 형식의 쇼트 영상이 꾸준히 '
                            '조회수를 모으는 추세이며, 올해도 모나카·호지차·말차 계열이 가을 맛 키워드 상위권을 차지하고 있다.'],
    'flavor_bars': [['말차', 14], ['초코', 11], ['호지차', 9], ['밤', 6], ['버터스카치', 5]],
    'pack_bars': [['모나카', 10], ['컵', 9], ['한정판 패키지', 7], ['바', 5], ['콜라보 패키지', 4]],
    'content_bars': [['아이스 슈트 챌린지', 28], ['아이스캐치 챌린지', 5]],
    'refs_intro': '이번 주 일본 리포트는 아래 7건의 기사·자료를 참고해 작성되었습니다.',
    'refs': [ { 'num': 1,
                'title': '세븐일레븐, 생초코·호지차모나카 신작 2종 발표',
                'note': '11월17일 한정 출시된 생초코 아이스·쇼차모나카 소개.',
                'kind': '신제품',
                'thumb_url': None},
              { 'num': 2,
                'title': '하겐다즈X세븐일레븐 말차 쇼콜라 타르트 발표',
                'note': '11월24일 출시 예정인 공동개발 신제품 소개.',
                'kind': '신제품',
                'thumb_url': None},
              { 'num': 3,
                'title': "서티원 11월 플레이버 '로열 버터스카치 앤 토피'",
                'note': '배스킨라빈스 일본의 11월 한정 신메뉴 소식.',
                'kind': '신제품',
                'thumb_url': None},
              { 'num': 4,
                'title': '편의점 겨울 신작 아이스 특집',
                'note': '세븐·로손·훼미리마트 겨울 아이스 라인업 특집.',
                'kind': '뉴스',
                'thumb_url': None},
              { 'num': 5,
                'title': '아이스 슈트 챌린지 쇼트 영상',
                'note': '초대형 아이스크림 챌린지 쇼츠 영상.',
                'kind': '바이럴',
                'thumb_url': 'https://img.youtube.com/vi/keKkiuH4w1M/hqdefault.jpg'},
              { 'num': 6,
                'title': "가리가리군 '가쓴토미캉' CM 분석",
                'note': '아카기유업의 올해 광고 캠페인 회고 기사.',
                'kind': '광고',
                'thumb_url': None},
              { 'num': 7,
                'title': '편의점 아이스 카테고리 뉴스 모음',
                'note': '편의점 아이스크림 신제품을 다룬 업계 뉴스 모음.',
                'kind': '뉴스',
                'thumb_url': None}]}]
OVERVIEW = { 'highlights': [ ('#C85476', "한국, 과즙 터지는 '프로피셔스 망고' 아이스크림이 SNS發 품절 대란을 일으키다"),
                  ('#7E9A4E', '미국, 배스킨라빈스가 두바이 초콜릿 영감 피스타치오 바를 11월의 맛으로 선정'),
                  ('#5B7F3A', '일본, 세븐일레븐과 하겐다즈가 공동 개발한 말차 쇼콜라 타르트를 11월24일 출시 예정')],
  'table_rows': [ ('한국', '딸기', '1', '1', '딸기, 망고, 민트', '#FCEAF0'),
                  ('미국', '피스타치오', '4', '1', '피스타치오, 캐러멜, 페퍼민트', '#EFF3DE'),
                  ('일본', '말차', '5', '1', '말차, 초코, 호지차', '#E8F0DE')],
  'analysis': '이번 주 세 시장 모두 가을에서 겨울로 넘어가는 시즌 전환기 신제품 경쟁이 두드러졌다. 한국은 배스킨라빈스·빙그레 등 기존 강자보다 체험형 SNS '
              "아이템인 '프로피셔스 망고'가 더 큰 화제를 모으며 바이럴 콘텐츠의 영향력을 재확인시켰다. 미국은 홀리데이 시즌을 앞두고 데어리퀸·제니스·팻보이 등 "
              "복수 브랜드가 동시다발적으로 신제품을 쏟아내는 한편, '크루아상 아이스크림' 챌린지 같은 레시피형 바이럴이 꾸준히 생명력을 이어가는 모습을 보였다. "
              '일본은 세븐일레븐을 축으로 한 편의점·브랜드 콜라보(롯데, 하겐다즈)가 집중되며 말차·호지차 등 전통 찻잎 풍미가 다시 강세를 보였다. 전체적으로 '
              '브랜드 모니터링에서는 배스킨라빈스가 세 시장에서 고르게 언급되며 이번 주 가장 활발한 글로벌 브랜드로 나타났다.'}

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
