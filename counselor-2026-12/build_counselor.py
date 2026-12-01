#!/usr/bin/env python3
"""상담실장 채용공고 HTML 생성 (코디네이터 HTML 템플릿 + Figma 확정 문구).
사용: build_counselor.py <템플릿.html> <출력폴더> <이미지 기준 주소>
출력: index.html(전체, 이미지 절대주소) / paste.html(스타일+본문) / index_local.html(PC 확인용, images/)
"""
import re, sys, json, html as H
from pathlib import Path

TPL, OUT, BASE = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
if not BASE.endswith('/'):
    BASE += '/'
s = TPL.read_text(encoding='utf-8')
e = lambda t: H.escape(t, quote=False)

TITLE = '비오페이스 채용 | 강남 신사 피부과 상담실장 모집 (병원 상담실장 공채)'
DESC = ('강남 신사 비오페이스의원에서 상담실장을 모집합니다. 내원 고객 관리, 미용 시술 고객 유치 및 상담·관리, 고객 영업 기획. '
        '정규직, 주 5일, 초대졸 이상, 피부과·병원 경력 2년 이상, 연봉 협의.')
KW = '상담실장 채용, 병원 상담실장, 피부과 상담실장, 피부과 상담 채용, 강남 병원 채용, 신사역 병원 채용, 비오페이스 채용'
OG_T = '[비오페이스] 강남 신사 피부과 상담실장 채용'
OG_D = '뷰티 선도 병원 강남지역 클리닉 공채 – 상담실장 모집. 정규직 · 주 5일 · 연봉 협의'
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

duties = '내원 고객 관리, 미용 시술 고객 유치 및 상담·관리, 고객 영업 기획 (이벤트, 수가, 시장조사 등)'
quals = '피부과, 병원 경력 2년 이상, 초대졸 이상'
prefs = '영업력 보유자 우대, 기획력 및 리더십 보유자 우대, 진실되고 긍정적인 인성 보유자 우대, 고객만족 서비스 마인드 보유자 우대'
ld = {
    "@context": "https://schema.org/", "@type": "JobPosting",
    "title": "상담실장 (강남 신사 비오페이스의원)",
    "description": (f"<p>비오페이스의원(강남 신사)에서 함께할 상담실장을 모집합니다.</p>"
                    f"<p>주요 업무: {duties}</p><p>자격 요건: {quals}</p><p>우대 사항: {prefs}</p>"
                    "<p>근무 시간: 주 5일제, 주당 40시간, 9시 30분~20시 순환</p>"
                    "<p>급여: 연봉 협의, 경력에 따라 업계 최고 대우</p>"
                    "<p>전형 절차: 지원서 접수 ▶ 서류 합격자 통보 ▶ 면접 ▶ 최종 합격자 통보</p>"),
    "datePosted": DATE_POSTED, "employmentType": "FULL_TIME", "directApply": False,
    "hiringOrganization": {"@type": "Organization", "name": "비오페이스의원 (BIOFACE CLINIC)", "sameAs": "https://bioface.kr"},
    "jobLocation": {"@type": "Place", "address": {"@type": "PostalAddress", "streetAddress": "강남대로 605 휴먼타워 10층",
                    "addressLocality": "서초구", "addressRegion": "서울특별시", "addressCountry": "KR"}},
    "educationRequirements": {"@type": "EducationalOccupationalCredential", "credentialCategory": "associate degree"},
    "experienceRequirements": {"@type": "OccupationalExperienceRequirements", "monthsOfExperience": 24},
    "jobBenefits": "4대보험, 퇴직연금, 중식 제공, 연차 휴가, 연차 수당, 생일 수당, 상여금, 휴게실, 직원 할인, 각종 행사, 명절 선물, 인센티브, 오버타임 보상, 유니폼 지급",
}
s = sub1(r'<script type="application/ld\+json">.*?</script>',
         '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n</script>', s)
s = s.replace('</style>', '\n.nb{white-space:nowrap}\n</style>', 1)

# ---------- hero (직무명만 교체) ----------
s = sub1(r'<span class="job">.*?</span>', '<span class="job">(상담실장)</span>', s)
s = sub1(r'alt="강남 신사역 비오페이스의원이 위치한 휴먼타워 야경"', 'alt="강남 신사역 비오페이스의원이 위치한 건물 야경"', s)

# ---------- 모집요강 표 ----------
s = s.replace('비오페이스 코디네이터 모집요강 (모집분야, 주요업무, 자격요건, 우대사항, 인원)',
              '비오페이스 상담실장 모집요강 (모집분야, 주요업무, 자격요건, 우대사항, 인원)')
def nb(text):
    out = []
    for part in text.split('\n'):
        out.append(' '.join(f'<span class="nb">{e(w)}</span>' if (('/' in w or '·' in w) and len(w) <= 6) else e(w) for w in part.split(' ')))
    return '<br>'.join(out)
def ul(items):
    return '<ul>\n' + '\n'.join(f'            <li>{nb(i)}</li>' for i in items) + '\n          </ul>'
main_items = ['내원 고객 관리', '미용 시술 고객 유치 및 상담·관리', '고객 영업 기획\n(이벤트, 수가, 시장조사 등)']
req_items = ['피부과, 병원 경력 2년 이상', '초대졸 이상']
pref_items = ['영업력 보유자 우대', '기획력 및 리더십 보유자 우대', '진실되고 긍정적인 인성 보유자 우대', '고객만족 서비스 마인드 보유자 우대']
tbody = f'''<tbody>
        <tr>
          <th class="c1" scope="row" rowspan="3">상담실장</th>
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

# ---------- 급여조건 / 근무조건 ----------
sal = ('<section class="sec nopad-top" id="salary" aria-labelledby="t-salary">\n    <h2 id="t-salary">급여조건</h2>\n    <ul class="dots">\n'
       '      <li>연봉 협의</li>\n      <li>경력에 따라 업계 최고 대우</li>\n    </ul>\n  </section>')
s = sub1(r'<section class="sec nopad-top" id="salary".*?</section>', sal, s)
cond = ('<section class="sec nopad-top" id="conditions" aria-labelledby="t-cond">\n    <h2 id="t-cond">근무조건</h2>\n    <ul class="dots">\n'
        '      <li>근무형태 : 정규직 (팀원)</li>\n'
        '      <li>근무지 : <address style="display:inline;font-style:normal">서울시 서초구 강남대로 605, 휴먼타워 10층 (3호선, 신사역 4번 출구 바로 앞)</address></li>\n'
        '      <li>근무부서 : 상담팀</li>\n'
        '      <li>근무시간 : 주 5일제, 주당 40시간, 9시 30분~20시 순환</li>\n    </ul>\n  </section>')
s = sub1(r'<section class="sec nopad-top" id="conditions".*?</section>', cond, s)

# ---------- 복리후생: 시안과 같이 라벨만 ----------
s = re.sub(r'<small>.*?</small>', '', s, flags=re.S)

# ---------- 지원 방법(이메일 표기), 문의 ----------
s = sub1(r'이메일 \(<a href="mailto:service@bioface.kr">service@bioface.kr</a>\) 접수',
         '이메일 ( <a href="mailto:service@bioface.kr">service@bioface.kr</a> ) 접수', s)
contact = ('<section class="sec nopad-top" id="contact" aria-labelledby="t-contact">\n    <h2 id="t-contact">문의</h2>\n    <ul class="dots">\n'
           '      <li>연락처 : <a href="tel:18338838">1833-8838</a>, <a href="tel:01041638839">010-4163-8839</a> (담당자)</li>\n'
           '      <li>(입사지원 서류에 허위 사실이 있는 경우, 채용확정 이후라도, 취소될 수 있습니다.)</li>\n    </ul>\n  </section>')
s = sub1(r'<section class="sec nopad-top" id="contact".*?</section>', contact, s)

# ---------- 이미지 경로 / 출력 ----------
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
