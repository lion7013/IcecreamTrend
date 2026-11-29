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

FONT_DIR = "/tmp/claude-0/-home-user-IcecreamTrend/8a41a373-ddb7-5f31-a1d8-6c07a2abadf9/scratchpad/fonts"
reg_path = os.path.join(FONT_DIR, "NotoSansKR-Regular.ttf")
bold_path = os.path.join(FONT_DIR, "NotoSansKR-Bold.ttf")
italic_path = os.path.join(FONT_DIR, "NotoSansKR-Regular.ttf")
pdfmetrics.registerFont(TTFont("KR", reg_path))
pdfmetrics.registerFont(TTFont("KR-Bold", bold_path))
pdfmetrics.registerFont(TTFont("KR-Italic", italic_path))
kr_prop = fm.FontProperties(fname=reg_path)
kr_bold_prop = fm.FontProperties(fname=bold_path)

REPORT_DATE = "2026.11.29"
REPORT_RANGE = "2026.11.23 - 11.29"
OUT_PDF = "docs/reports/2026-11-29-ice-cream-trends.pdf"
COUNTRIES = [{'key': 'kr',
  'name': '한국',
  'flavor': '버터',
  'soft': '#F3E3D8',
  'mid': '#D9A26B',
  'deep': '#A66A1C',
  'headline': "배스킨라빈스 겨울 라인업과 '투게더 젤라또 챌린지' 화제",
  'summary_paragraphs': ["이번 주 한국 아이스크림 시장은 배스킨라빈스가 주도했다. 11월 이달의 맛으로 공개한 '골든 프랄린 버터'는 프랑스 이즈니 생메르 "
                         "버터를 베이스로 프랄린 슈가 리본을 더한 프리미엄 제품으로, '워크샵 by 배스킨라빈스'에서 열린 봉주르 빌리지 콘셉트 행사를 "
                         "통해 소개됐다. 뒤이어 크리스마스 캠페인 '홀리데이 판타지' 케이크 라인업을 선보였고, 영국 라이프스타일 브랜드 '헌터'와 협업한 "
                         '슬리퍼·이어머프·패딩 블랭킷 등 겨울 굿즈 2종도 추가로 공개하며 연말 시즌 마케팅에 속도를 냈다.',
                         "소비자 사이에서는 빙그레 '투게더'를 숟가락으로 오래 저어 꾸덕한 젤라또 질감으로 바꾸는 이른바 '투게더 젤라또' 레시피가 "
                         'SNS에서 퍼지며 눈길을 끌었다. 빙그레 측은 공식 캠페인은 아니라면서도 저온에서 저어 얼리는 젤라또 공정 원리로 설명을 '
                         "내놓았다. 한편 한화 계열 프리미엄 아이스크림 브랜드 '벤슨'은 압구정 1호점에 크리스마스 테마 장식을 적용하고 '블루밍 "
                         "저지밀크', '골든 초콜릿무스' 신제품 케이크를 선보이며 연말 수요를 공략했다."],
  'flavor_bars': [['버터/프랄린', 8], ['초콜릿', 7], ['바닐라', 6], ['밀크', 5], ['카라멜', 4]],
  'pack_bars': [['홀리데이 기프트 패키지', 7], ['케이크 박스', 6], ['겨울 굿즈 세트', 5], ['미니컵', 4], ['리미티드 틴케이스', 3]],
  'content_bars': [['투게더 젤라또 챌린지 SNS 확산', 32],
                   ['헌터 협업 굿즈 공개 반응', 18],
                   ['홀리데이 판타지 케이크 라인업', 15],
                   ['골든 프랄린 버터 언텁쇼', 12],
                   ['벤슨 크리스마스 신제품 케이크', 9]],
  'refs_intro': '이번 주 한국 아이스크림 뉴스는 배스킨라빈스의 연말 신제품 소식과 SNS발 챌린지가 중심이었다.',
  'refs': [{'num': 1,
            'title': "SPC 배스킨라빈스, '헌터'와 협업한 크리스마스 굿즈 2종 공개",
            'note': '영국 브랜드 헌터와 협업한 겨울 굿즈 2종 소개.',
            'kind': '광고',
            'thumb_url': ''},
           {'num': 2,
            'title': "배스킨라빈스 '홀리데이 판타지' 크리스마스 캠페인 공개",
            'note': "2026 크리스마스 캠페인 '홀리데이 판타지' 케이크 소개.",
            'kind': '신제품',
            'thumb_url': ''},
           {'num': 3,
            'title': "배스킨라빈스 11월 이달의 맛 '골든 프랄린 버터'",
            'note': "11월 이달의 맛 '골든 프랄린 버터' 출시 소식.",
            'kind': '신제품',
            'thumb_url': ''},
           {'num': 4,
            'title': '투게더 저어 먹으면 젤라또 된다?...빙그레에 물어봤다',
            'note': '투게더를 저어 젤라또로 바꾸는 SNS 챌린지 소개.',
            'kind': 'SNS',
            'thumb_url': ''},
           {'num': 5,
            'title': '벤슨, 크리스마스 신제품 케이크 공개',
            'note': '벤슨 크리스마스 신제품 케이크 2종 출시 소식.',
            'kind': '신제품',
            'thumb_url': ''}]},
 {'key': 'us',
  'name': '미국',
  'flavor': '피스타치오',
  'soft': '#EFF3DE',
  'mid': '#B7CE8C',
  'deep': '#7E9A4E',
  'headline': '배스킨라빈스 두바이초콜릿 피스타치오, 11월 미국 아이스크림 화제 1위',
  'summary_paragraphs': ["배스킨라빈스는 11월 이달의 맛으로 피스타치오와 초콜릿을 섞은 '두바이초콜릿 피스타치오 아이스크림'을 선보였다. 지난해 전 "
                         "세계적으로 유행한 '두바이초콜릿' 트렌드를 아이스크림에 그대로 옮긴 제품으로, 피스타치오 크림과 카다이프(튀긴 페이스트리) 조각이 "
                         '어우러진 선데와 쉐이크도 함께 출시됐다. 업계 매체들은 이번 라인업이 지난해 추수감사절 시즌 첫 출시 이후 가장 반응이 뜨거운 '
                         '재출시라고 평가했다.',
                         '같은 시기 제니스 스플렌디드 아이스크림은 11월 11일 스티키 토피 푸딩 등 겨울 시즌 신제품을 공개했고, 페이보이 아이스크림은 '
                         '페퍼민트·진저브레드 맛 샌드위치를 한정 출시했다. 데어리퀸도 홀리데이 블리자드 신메뉴를 선보이며 연말 시즌 경쟁에 합류했다. 한편 '
                         "SNS에서는 버터에 소프트서브를 적신 뒤 소금을 뿌려 먹는 '버터 디핑 소프트서브'가 틱톡을 중심으로 계속 화제를 모으고 있다."],
  'flavor_bars': [['피스타치오(두바이초콜릿)', 16], ['페퍼민트', 11], ['토피 푸딩', 9], ['진저브레드', 7], ['솔티드 버터', 6]],
  'pack_bars': [['선데·쉐이크', 13], ['샌드위치바', 10], ['파인트', 9], ['블리자드컵', 8], ['소프트서브콘', 7]],
  'content_bars': [['두바이초콜릿 피스타치오 리뷰 화제', 31],
                   ['버터 디핑 소프트서브 틱톡 트렌드', 27],
                   ['제니스 홀리데이 라인업 공개', 19],
                   ['페이보이 홀리데이 샌드위치 출시', 15],
                   ['데어리퀸 홀리데이 블리자드', 13]],
  'refs_intro': '이번 주 미국 아이스크림 뉴스는 두바이초콜릿 피스타치오와 겨울 신제품 소식이 중심이었다.',
  'refs': [{'num': 1,
            'title': 'Baskin-Robbins debuts the Dubai Chocolate Collection and brings back Turkey '
                     'Cake',
            'note': '두바이초콜릿 트렌드를 반영한 11월의 맛 출시 소식.',
            'kind': '신제품',
            'thumb_url': ''},
           {'num': 2,
            'title': 'Baskin Robbins taps viral Dubai chocolate trend with limited-time menu',
            'note': '배스킨라빈스의 바이럴 트렌드 마케팅 활용 사례 보도.',
            'kind': '광고',
            'thumb_url': ''},
           {'num': 3,
            'title': "Jeni's Splendid Ice Creams unveils new seasonal holiday flavour",
            'note': "제니스의 겨울 시즌 '스티키 토피 푸딩' 신제품 소개.",
            'kind': '신제품',
            'thumb_url': ''},
           {'num': 4,
            'title': 'FatBoy Ice Cream launches limited-edition peppermint and gingerbread '
                     'sandwiches',
            'note': '페이보이의 페퍼민트·진저브레드 샌드위치 출시 소식.',
            'kind': '신제품',
            'thumb_url': ''},
           {'num': 5,
            'title': 'Dairy Queen Is Releasing a New Holiday Blizzard—Plus Bringing Back a Fan '
                     'Favorite',
            'note': '데어리퀸 홀리데이 블리자드 신메뉴 출시 소식.',
            'kind': '신제품',
            'thumb_url': ''},
           {'num': 6,
            'title': 'People Are Dipping Their Ice Cream in Salted Butter, and It Looks Amazing',
            'note': '버터에 소프트서브를 담그는 틱톡 트렌드 소개.',
            'kind': '바이럴',
            'thumb_url': ''}]},
 {'key': 'jp',
  'name': '일본',
  'flavor': '초코',
  'soft': '#EFDDD0',
  'mid': '#C89173',
  'deep': '#6B4226',
  'headline': '일본, 피노 아몬드 품절 대란·하겐다즈 신작 초콜릿 러시',
  'summary_paragraphs': ["이번 주 일본 아이스크림 시장의 가장 큰 화제는 모리나가의 '피노 젠부 아몬드'였다. 피노 출시 50주년을 기념해 아몬드맛만 "
                         '21개 담은 한정판으로, 발매 직후 SNS에서 반응이 폭발하며 다음날 곳곳에서 품절 소식이 이어졌다. 오랫동안 아몬드맛만 더 먹고 '
                         '싶다던 팬들의 요청이 현실화되면서, 단종 위기를 겪었던 과거 서사까지 재조명받는 분위기다. 세븐일레븐은 하겐다즈와 공동 개발한 '
                         "한정판 '말차 쇼콜라 타르트~베리와 함께~'를 11월 24일 선보이며 겨울 프리미엄 라인업을 강화했다.",
                         "신제품 쪽에서는 하겐다즈가 새 '케이크바' 시리즈 1호로 나무딸기 가토 쇼콜라를, 크리스피 샌드로는 밤과 카시스 파르페를 동시에 "
                         "출시해 겨울 시즌 공세를 펼쳤다. 아카기유업은 '가리가리군'의 자매 브랜드 '가리코짱'을 9년 만에 새 맛인 더블 몽블랑으로 "
                         "되살려 눈길을 끌었다. 배스킨라빈스 재팬은 '로열 버터스코치 앤 토피'를 11월 1일 출시했고, 롯데는 세븐일레븐향 호지차 모나카 "
                         '신제품을 선보이며 초콜릿과 밤, 호지차가 뒤섞인 다채로운 한 주를 완성했다.'],
  'flavor_bars': [['초코', 9], ['밤', 6], ['아몬드', 6], ['호지차', 4], ['딸기', 4]],
  'pack_bars': [['바', 8], ['모나카', 5], ['케이크바', 5], ['파르페컵', 4], ['미니컵', 4]],
  'content_bars': [['피노 아몬드 품절 화제', 18],
                   ['가리코짱 몽블랑 신제품 소식', 9],
                   ['하겐다즈 말차타르트 리뷰', 7],
                   ['배스킨라빈스 버터스코치 리뷰', 6],
                   ['롯데 호지차모나카 소식', 5]],
  'refs_intro': '이번 주 일본 아이스크림 뉴스는 피노 품절 대란과 하겐다즈·가리코짱 신제품 소식이 중심이었다.',
  'refs': [{'num': 1,
            'title': '세븐일레븐 한정 하겐다즈 말차 쇼콜라 타르트',
            'note': '세븐일레븐 한정 말차 쇼콜라 타르트 발매 소식.',
            'kind': '신제품',
            'thumb_url': ''},
           {'num': 2,
            'title': '피노 아몬드맛 품절 대란 전말',
            'note': '피노 아몬드맛 한정판 품절 대란 전말 소개.',
            'kind': '바이럴',
            'thumb_url': ''},
           {'num': 3,
            'title': '하겐다즈 신규 케이크바 시리즈',
            'note': "하겐다즈 신규 '케이크바' 시리즈 1호 소개.",
            'kind': '신제품',
            'thumb_url': ''},
           {'num': 4,
            'title': '가리코짱 더블 몽블랑 신제품',
            'note': "가리코짱 9년 만의 신제품 '더블 몽블랑' 소개.",
            'kind': '신제품',
            'thumb_url': ''},
           {'num': 5,
            'title': '배스킨라빈스 로열 버터스코치 앤 토피',
            'note': '배스킨라빈스 재팬 로열 버터스코치 앤 토피 소개.',
            'kind': '신제품',
            'thumb_url': ''},
           {'num': 6,
            'title': '롯데 호지차 모나카 신제품',
            'note': '롯데의 세븐일레븐향 호지차 모나카 신제품 소개.',
            'kind': '뉴스',
            'thumb_url': ''},
           {'num': 7,
            'title': '모리나가 MOW PRIME 딸기러버즈',
            'note': '모리나가 MOW PRIME 딸기러버즈 한정판 소개.',
            'kind': '뉴스',
            'thumb_url': ''}]}]

OVERVIEW = {'highlights': [('#A66A1C', '배스킨라빈스, 11월 골든 프랄린 버터·크리스마스 케이크·헌터 협업 굿즈 공개'),
                ('#7E9A4E', '배스킨라빈스 두바이초콜릿 피스타치오가 미국 아이스크림 화제 1위'),
                ('#6B4226', '피노 아몬드맛 한정판, 발매 직후 품절 대란')],
 'table_rows': [('한국', '버터', '3', '1', '버터/프랄린', '#F3E3D8'),
                ('미국', '피스타치오', '4', '1', '피스타치오(두바이초콜릿)', '#EFF3DE'),
                ('일본', '초코', '4', '1', '초코', '#EFDDD0')],
 'analysis': "이번 주 한국·미국·일본 3개 시장에서는 배스킨라빈스가 공통적으로 가장 활발한 신제품 활동을 보였다. 한국에서는 '골든 프랄린 버터'와 크리스마스 "
             '케이크·굿즈로 연말 마케팅을 선점했고, 미국에서는 두바이초콜릿 트렌드를 반영한 피스타치오 신메뉴가 가장 큰 화제를 모았다. 일본에서는 하겐다즈가 '
             '세븐일레븐과 협업한 말차 쇼콜라 타르트와 신규 케이크바 시리즈로 공세를 펼쳤다. 맛 측면에서는 버터·피스타치오·초콜릿 등 묵직하고 진한 풍미가 세 시장 '
             '모두에서 두드러졌으며, SNS발 바이럴 콘텐츠가 소비자 반응을 이끌었다. 연말 시즌이 가까워지며 각 시장 모두 홀리데이 한정판과 브랜드 협업이 '
             '두드러지는 공통 흐름을 보였다.'}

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
