#!/usr/bin/env python3
"""총괄실장 채용공고 HTML 생성 (코디네이터 HTML 템플릿 + Figma 확정 문구).
사용: build_head_manager.py <템플릿.html> <출력폴더> <이미지 기준 주소>
출력: index.html(전체, 이미지 절대주소) / paste.html(스타일+본문) / index_local.html(PC 확인용, images/)
"""
import re, sys, json, html as H
from pathlib import Path

TPL, OUT, BASE = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
if not BASE.endswith('/'):
    BASE += '/'
s = TPL.read_text(encoding='utf-8')
e = lambda t: H.escape(t, quote=False)

JOB = '총괄실장(본부장)'
TITLE = '비오페이스 채용 | 강남 신사 피부과 클리닉 총괄실장(본부장) 모집'
DESC = ('함께 성장해 나갈 인재를 기다립니다. 강남 신사 비오페이스의원 총괄실장(본부장) 모집 - '
        '미용 시술 고객 유치 및 상담/관리, 병원 전체 직원관리. 정규직, 주 5일, 초대졸 이상, '
        '경력 10년 이상(성형/피부 등 근무 경력자), 연봉 협의.')
KW = '총괄실장 채용, 병원 총괄실장, 피부과 총괄실장, 병원 본부장 채용, 강남 병원 채용, 신사역 병원 채용, 비오페이스 채용'
OG_T = '[비오페이스] 강남 신사 피부과 클리닉 총괄실장(본부장) 채용'
OG_D = '뷰티 선도 병원 강남지역 피부과 클리닉 – 총괄실장 모집. 정규직 · 주 5일 · 연봉 협의'
DATE_POSTED = '2026-12-01'

def sub1(pat, repl, text, flags=re.S):
    new, n = re.subn(pat, lambda m: repl, text, count=1, flags=flags)
    if n != 1:
        raise SystemExit('패턴을 찾지 못함: ' + pat[:60])
    return new

# ---------- head ----------
s = sub1(r'<title>.*?</title>', f'<title>{e(TITLE)}</title>', s)
s = sub1(r'<meta name="description" content=".*?">', f'<meta name="description" content="{H.escape(DESC)}">', s)
s = sub1(r'<meta name="keywords" content=".*?">', f'<meta name="keywords" content="{H.escape(KW)}">', s)
s = sub1(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{H.escape(OG_T)}">', s)
s = sub1(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{H.escape(OG_D)}">', s)
s = sub1(r'<meta property="og:image" content=".*?">', f'<meta property="og:image" content="{BASE}hero-building.jpg">', s)

duties = '미용 시술 고객 유치 및 상담/관리, 병원 전체 직원관리 및 총괄 본부장 역할, 고객 관리/응대 체계 업그레이드'
quals = '학력 : 초대졸 이상, 경력 : 10년 이상 (성형/피부 등 근무 경력자), 소양 : 정확하고 치밀한 소통 능력 및 피드백'
prefs = '영업력/기획력/리더십/책임감 보유자 우대, 진실되고 긍정적인 인성 보유자 우대, 간호조무사 및 피부관리사 자격증 보유자 우대 (필수는 아님), 해외 사업 경험자 우대 (필수는 아님)'
ld = {
    "@context": "https://schema.org/", "@type": "JobPosting",
    "title": "총괄실장(본부장) (강남 신사 비오페이스의원)",
    "description": (f"<p>비오페이스의원(강남 신사)에서 함께 성장해 나갈 총괄실장(본부장)을 모집합니다.</p>"
                    f"<p>주요 업무: {duties}</p><p>자격 요건: {quals}</p><p>우대 사항: {prefs}</p>"
                    "<p>근무 시간: 주 5일제, 주당 40시간, 10시~20시 순환</p>"
                    "<p>급여: 연봉 협의, 동종 업계 최고 급여 대우 (경력에 따라 협의)</p>"
                    "<p>전형 절차: 지원서 접수 ▶ 서류 합격자 통보 ▶ 면접 ▶ 최종 합격자 통보</p>"),
    "datePosted": DATE_POSTED, "employmentType": "FULL_TIME", "directApply": False,
    "hiringOrganization": {"@type": "Organization", "name": "비오페이스의원 (BIOFACE CLINIC)", "sameAs": "https://bioface.kr"},
    "jobLocation": {"@type": "Place", "address": {"@type": "PostalAddress", "streetAddress": "강남대로 605 휴먼타워 10층",
                    "addressLocality": "서초구", "addressRegion": "서울특별시", "addressCountry": "KR"}},
    "educationRequirements": {"@type": "EducationalOccupationalCredential", "credentialCategory": "associate degree"},
    "experienceRequirements": {"@type": "OccupationalExperienceRequirements", "monthsOfExperience": 120},
    "jobBenefits": "4대보험, 퇴직연금, 중식 제공, 연차 휴가, 연차 수당, 생일 수당, 상여금, 휴게실, 직원 할인, 각종 행사, 명절 선물, 인센티브, 오버타임 보상, 유니폼 지급",
}
s = sub1(r'<script type="application/ld\+json">.*?</script>',
         '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n</script>', s)

# 부제(타이틀 아래 흰색 문구) 스타일
TAG_CSS = ("\n.nb{white-space:nowrap}\n/* 부제 (총괄실장) */\n.hero .tagline{position:absolute;left:var(--pad);top:35.6%;margin:0;color:#fff;"
           "font-size:clamp(12px,2.33vw,20px);line-height:1.4;letter-spacing:-.03em;white-space:nowrap;"
           "text-shadow:0 1px 8px rgba(0,0,0,.25)}\n")
s = s.replace('</style>', TAG_CSS + '</style>', 1)

# ---------- hero ----------
s = sub1(r'<h1>.*?</h1>',
         '<h1>\n      <span>(뷰티 선도 병원)</span>\n      <span>강남지역 피부과 클리닉</span>\n'
         '      <span class="job">총괄실장 모집</span>\n    </h1>\n'
         '    <p class="tagline">- 함께 성장해 나갈 인재를 기다립니다 -</p>', s)
s = sub1(r'alt="강남 신사역 비오페이스의원이 위치한 휴먼타워 야경"', 'alt="강남 신사역 비오페이스의원이 위치한 건물 야경"', s)

# ---------- 모집요강 표 ----------
s = s.replace('비오페이스 코디네이터 모집요강 (모집분야, 주요업무, 자격요건, 우대사항, 인원)',
              '비오페이스 총괄실장(본부장) 모집요강 (모집분야, 주요업무, 자격요건, 우대사항, 인원)')
def nb(text):
    # 슬래시가 들어간 단어는 중간에서 줄바꿈되지 않게 묶음 (글자는 그대로)
    return ' '.join(f'<span class="nb">{e(w)}</span>' if ('/' in w and len(w) <= 6) else e(w) for w in text.split(' '))
def ul(items):
    return '<ul>\n' + '\n'.join(f'            <li>{nb(i)}</li>' for i in items) + '\n          </ul>'
main_items = ['미용 시술 고객 유치 및 상담/관리', '병원 전체 직원관리 및 총괄 본부장 역할', '고객 관리/응대 체계 업그레이드']
req_items = ['학력 : 초대졸 이상', '경력 : 10년 이상 (성형/피부 등 근무 경력자)', '소양 : 정확하고 치밀한 소통 능력 및 피드백']
pref_items = ['영업력/기획력/리더십/책임감 보유자 우대', '진실되고 긍정적인 인성 보유자 우대',
              '간호조무사 및 피부관리사 자격증 보유자 우대 (필수는 아님)', '해외 사업 경험자 우대 (필수는 아님)']
tbody = f'''<tbody>
        <tr>
          <th class="c1" scope="row" rowspan="3">총괄실장<br>(본부장)</th>
          <td rowspan="3"><div class="list-wrap">{ul(main_items)}</div></td>
          <td><div class="list-wrap">{ul(req_items)}</div></td>
          <td class="c4" rowspan="3">0명</td>
        </tr>
        <tr><th class="sub" scope="col">우대사항</th></tr>
        <tr>
          <td><div class="list-wrap">{ul(pref_items)}</div>
          </td>
        </tr>
      </tbody>'''
s = sub1(r'<tbody>.*?</tbody>', tbody, s)

# ---------- 급여조건 섹션 제거 / 근무조건 교체 ----------
s = sub1(r'\s*<!-- 10 급여조건 -->\s*<section class="sec nopad-top" id="salary".*?</section>', '', s)
work = ['근무 형태 : 정규직 (본부장)', '근무 부서 : 프런트사업본부', '근무 시간 : 주 5일제, 주당 40시간, 10시~20시 순환',
        '급여 : 연봉 협의, 동종 업계 최고 급여 대우 (경력에 따라 협의)']
cond = ('<section class="sec nopad-top" id="conditions" aria-labelledby="t-cond">\n    <h2 id="t-cond">근무조건</h2>\n    <ul class="dots">\n'
        + '\n'.join(f'      <li>{e(w)}</li>' for w in work) + '\n    </ul>\n  </section>')
s = sub1(r'<section class="sec nopad-top" id="conditions".*?</section>', cond, s)

# ---------- 복리후생: 시안과 같이 라벨만 (설명 small 제거) ----------
s = re.sub(r'<small>.*?</small>', '', s, flags=re.S)
s = s.replace('오버타임 수당 지급', '')

# ---------- 근무지(별도 섹션) + 문의 ----------
loc = ('<!-- 14 근무지 -->\n  <section class="sec nopad-top" id="location" aria-labelledby="t-loc">\n    <h2 id="t-loc">근무지</h2>\n'
       '    <ul class="dots">\n      <li><address style="display:inline;font-style:normal">'
       '서울 서초구 강남대로 605 휴먼타워 10층 비오페이스의원 (신사역4번출구, 바로앞)</address></li>\n    </ul>\n  </section>\n\n  ')
s = sub1(r'<!-- 15 문의 -->', loc + '<!-- 15 문의 -->', s)
contact = ('<section class="sec nopad-top" id="contact" aria-labelledby="t-contact">\n    <h2 id="t-contact">문의</h2>\n    <ul class="dots">\n'
           '      <li>연락처 : <a href="tel:01041638839">010-4163-8839</a> (담당자)</li>\n'
           '      <li>(입사지원 서류에 허위사실이 발견될 경우, 채용확정 이후라도 채용이 취소될 수 있습니다.)</li>\n    </ul>\n  </section>')
s = sub1(r'<section class="sec nopad-top" id="contact".*?</section>', contact, s)

# ---------- P.S ----------
ps = ('<ul class="dots ps">\n      <li>잠깐 거쳐가는 직장이 아닌, 오랜 시간 같이 근무할 분을 찾습니다.<br>열정적이고 주인의식이 있는 분이면 더욱 좋겠습니다.<br>'
      '저희 병원과 함께, 비전을 펼치고자 하는 분의 적극 지원 바랍니다.</li>\n    </ul>')
s = sub1(r'<ul class="dots ps">.*?</ul>', ps, s)

# ---------- 이미지 경로 ----------
OUT.mkdir(parents=True, exist_ok=True)
local = s
full = s.replace('src="images/', f'src="{BASE}')
(OUT / 'index_local.html').write_text(local, encoding='utf-8')
(OUT / 'index.html').write_text(full, encoding='utf-8')
style = re.search(r'<style[^>]*>.*?</style>', full, re.S).group(0)
body = re.search(r'<body[^>]*>(.*)</body>', full, re.S).group(1).strip()
body = re.sub(r'<script.*?</script>', '', body, flags=re.S)
(OUT / 'paste.html').write_text(style + '\n' + body + '\n', encoding='utf-8')
print('OK', {p.name: p.stat().st_size for p in OUT.glob('*.html')})
