# -*- coding: utf-8 -*-
"""Apply 정선고 도쿄 3박4일 (2026.10.13~10.16) official schedule to guidebook."""
from pathlib import Path
import re

REPO = '261013_Tokyo'
p = Path(__file__).parent / 'index.html'
html = p.read_text(encoding='utf-8')

# --- Global replacements ---
reps = [
    ('260915_Osaka_JSG', REPO),
    ('[정선고] 오사카·교토·USJ 3박4일 - 스마트 가이드', '[정선고] 도쿄·하코네·디즈니 3박4일 - 스마트 가이드'),
    ('정선고등학교 오사카 3박4일 테마학습 안내 초안', '정선고등학교 도쿄 3박4일 테마학습 안내 초안'),
    ('[정선고] 🇯🇵 오사카·교토 탐방 가이드북', '[정선고] 🇯🇵 도쿄·하코네 탐방 가이드북'),
    ('오사카 · 교토 · 나라<br><span class="text-yellow-400 font-bold">전통과 테마파크의 조화</span>',
     '도쿄 · 하코네 · 디즈니<br><span class="text-yellow-400 font-bold">도시와 자연, 테마파크의 조화</span>'),
    ('USJ·교토·나라 핵심 코스', '도쿄·하코네·디즈니 핵심 코스'),
    ('유네스코 도다이지·사슴공원, 교토 청수사·아라시야마 대나무숲, 유니버설 스튜디오 재팬 1DAY 패스 등 학생들이 기대하는 하이라이트를 밀도 있게 구성했습니다.',
     '아사쿠사·오다이바, 하코네 온천지·芦ノ湖 해적선, 도쿄都청 전망대, 도쿄 디즈니랜드 1DAY 패스 등 공고문 기본코스를 반영했습니다.'),
    ('중식 2천엔, 석식 2.5천엔', '식사 협의예정 (디즈니 중식 자유식 3,000엔 지급)'),
    ('스마트 동선 및 확정 상세 일정', '스마트 동선 및 상세 일정'),
    ('TM-260915-JPOS', 'TM-261013-JPTK'),
    ('KE)오사카·교토·USJ 3박4일 정선고등학교 탐방 안내 초안', 'KE)도쿄·하코네·디즈니 3박4일 정선고등학교 탐방 안내 초안'),
    ('2026. 09. 15(화) ~ 09. 18(금) [3박4일]', '2026. 10. 13(화) ~ 10. 16(금) [3박4일]'),
    ('출국 9.15(화)', '출국 10.13(화)'),
    ('귀국 9.18(금)', '귀국 10.16(금)'),
    ('대한항공 KE723', '대한항공 KE703'),
    ('인천 09:35', '인천 10:10'),
    ('오사카(KIX) 11:20', '나리타(NRT) 도착'),
    ('대한항공 KE724', '대한항공 KE704'),
    ('오사카(KIX) 12:35', '나리타(NRT) 14:00'),
    ('인천 14:25', '인천 도착(석식)'),
    ('오전 06:35경 공항 집결', '오전 07:10경 학교·공항 이동'),
    ('오사카 현지 날씨', '도쿄 현지 날씨'),
    ('가을(9월 중·실버위크)', '가을(10월 중)'),
    ('tm_jpos_', 'tm_jptk_'),
    ("new Date('2026-09-15T00:00:00')", "new Date('2026-10-13T00:00:00')"),
    ("new Date('2026-09-18T23:59:59')", "new Date('2026-10-16T23:59:59')"),
    ('2026.09.15(화) ~ 09.18(금) | 3박 4일', '2026.10.13(화) ~ 10.16(금) | 3박 4일'),
    ('사라사호텔 도톤보리 / IP CITY OSAKA 또는 동급', '3성급 이상 호텔 (2인1실 기준)'),
    ('(또는 동급 오사카 시내 호텔 3박)', '(도쿄 일대 3박)'),
    ('오사카 시내 호텔 전경', '도쿄 시내 호텔 전경'),
    ('오사카 난바·신오사카 접근성', '도쿄 시내 접근성'),
    ('장평초 스마트 가이드북', '정선고 스마트 가이드북'),
    ('// 2. Weather API (Fukuoka coords: 34.6937, 135.5023)',
     '// 2. Weather API (Tokyo coords: 35.6762, 139.6503)'),
    ('latitude=34.6937&longitude=135.5023', 'latitude=35.6762&longitude=139.6503'),
    ('// 1. D-Day Logic (Exact Dates from PDF: Sep 28 to Oct 02, 2026)',
     '// 1. D-Day Logic (2026.10.13 ~ 10.16)'),
]
for a, b in reps:
    html = html.replace(a, b)

# Remove duplicate 4일차 map button
html = html.replace(
    '''<button onclick="changeMapAndTab('day4')" class="map-tab-btn px-4 py-2 rounded-full border border-slate-300 bg-white text-slate-600 hover:bg-slate-50 text-sm font-bold shrink-0">4일차</button>
                            <button onclick="changeMapAndTab('day4')" class="map-tab-btn px-4 py-2 rounded-full border border-slate-300 bg-white text-slate-600 hover:bg-slate-50 text-sm font-bold shrink-0">4일차</button>''',
    '''<button onclick="changeMapAndTab('day4')" class="map-tab-btn px-4 py-2 rounded-full border border-slate-300 bg-white text-slate-600 hover:bg-slate-50 text-sm font-bold shrink-0">4일차</button>'''
)

spots_block = """        const spots = {
            school: { c: [37.1365, 128.6710], t: "정선고등학교", col: '#004098', i: "🏫" },
            icn: { c: [37.4602, 126.4407], t: "인천국제공항", col: '#004098', i: "✈️" },
            nrt: { c: [35.7647, 140.3864], t: "나리타국제공항", col: '#004098', i: "✈️" },
            hotel: { c: [35.6895, 139.6917], t: "도쿄 시내 호텔", col: '#6366f1', i: "🏨" },
            asakusa: { c: [35.7148, 139.7967], t: "아사쿠사·나카미세", col: '#dc2626', i: "⛩️" },
            odaiba: { c: [35.6285, 139.7745], t: "오다이바·레인보우브릿지", col: '#2563eb', i: "🌉" },
            owakudani: { c: [35.2418, 139.0196], t: "오와쿠다니", col: '#78716c', i: "♨️" },
            hakone: { c: [35.2048, 139.0258], t: "하코네신사", col: '#059669', i: "⛩️" },
            ashi: { c: [35.2033, 139.0253], t: "芦ノ湖 해적선", col: '#0891b2', i: "⛵" },
            tocho: { c: [35.6896, 139.6922], t: "도쿄都청 전망대", col: '#7c3aed', i: "🏙️" },
            tdl: { c: [35.6329, 139.8804], t: "도쿄 디즈니랜드", col: '#ec4899', i: "🏰" },
            aeon: { c: [35.7731, 140.3874], t: "나리타 이온몰", col: '#f59e0b', i: "🛍️" }
        };

        const routes = {
            all: {
                p: ['school', 'icn', 'nrt', 'asakusa', 'odaiba', 'hotel', 'owakudani', 'hakone', 'ashi', 'tocho', 'tdl', 'aeon', 'nrt', 'icn', 'school'],
                l: [
                    { pts: [spots.school.c, spots.icn.c, spots.nrt.c], c: '#64748b', dash: true },
                    { pts: [spots.nrt.c, spots.asakusa.c, spots.odaiba.c, spots.hotel.c], c: '#2563eb' },
                    { pts: [spots.hotel.c, spots.owakudani.c, spots.hakone.c, spots.ashi.c, spots.tocho.c, spots.hotel.c], c: '#059669' },
                    { pts: [spots.hotel.c, spots.tdl.c, spots.hotel.c], c: '#ec4899' },
                    { pts: [spots.hotel.c, spots.aeon.c, spots.nrt.c, spots.icn.c, spots.school.c], c: '#64748b', dash: true }
                ]
            },
            day1: { p: ['school', 'icn', 'nrt', 'asakusa', 'odaiba', 'hotel'], l: [
                { pts: [spots.school.c, spots.icn.c], c: '#64748b', dash: true },
                { pts: [spots.icn.c, spots.nrt.c], c: '#64748b', dash: true },
                { pts: [spots.nrt.c, spots.asakusa.c, spots.odaiba.c, spots.hotel.c], c: '#2563eb' }
            ]},
            day2: { p: ['hotel', 'owakudani', 'hakone', 'ashi', 'tocho', 'hotel'], l: [{ pts: [spots.hotel.c, spots.owakudani.c, spots.hakone.c, spots.ashi.c, spots.tocho.c, spots.hotel.c], c: '#059669' }] },
            day3: { p: ['hotel', 'tdl', 'hotel'], l: [{ pts: [spots.hotel.c, spots.tdl.c, spots.hotel.c], c: '#ec4899' }] },
            day4: { p: ['hotel', 'aeon', 'nrt', 'icn', 'school'], l: [
                { pts: [spots.hotel.c, spots.aeon.c, spots.nrt.c], c: '#3b82f6' },
                { pts: [spots.nrt.c, spots.icn.c, spots.school.c], c: '#64748b', dash: true }
            ]}
        };"""
html = re.sub(r'const spots = \{[\s\S]*?day4:.*?\n        \};', spots_block, html, count=1)
html = html.replace(
    "map = L.map('map', { scrollWheelZoom:false }).setView([34.6937, 135.5023], 8);",
    "map = L.map('map', { scrollWheelZoom:false }).setView([35.6762, 139.6503], 9);"
)

day1 = """                        <div id="day1" class="schedule-content p-6 md:p-8 animate-fade-in-up">
                            <div class="flex items-center gap-4 mb-8 border-b pb-4 schedule-mobile-head">
                                <div class="bg-blue-600 text-white text-xl font-bold w-12 h-12 rounded-xl flex items-center justify-center shrink-0">1일</div>
                                <div>
                                    <h3 class="font-bold text-xl text-slate-800">10.13(화) 학교 출발 · 도쿄 도착</h3>
                                    <span class="text-xs font-bold text-slate-500 bg-white px-2 py-1 rounded border border-slate-200 mt-2 inline-block">석: 협의예정</span>
                                </div>
                            </div>
                            <div class="bg-blue-100/50 border border-blue-200 p-4 rounded-xl mb-8">
                                <p class="text-sm text-blue-800 font-bold"><i class="fa-solid fa-lightbulb text-blue-600 mr-1"></i> 투어메이커 플래너 노트</p>
                                <p class="text-xs text-blue-900 mt-2 leading-relaxed">학교 집합 후 전용버스로 인천 이동, KE703 탑승 후 나리타 도착. 첫날은 아사쿠사 전통 거리와 오다이바 야경으로 도쿄 입문합니다.</p>
                            </div>
                            <div class="relative border-l-2 border-slate-300 ml-4 pl-6 space-y-6">
                                <div class="relative"><div class="timeline-dot bg-slate-400 ring-slate-100"></div><h4 class="font-bold text-base text-slate-800">학교 출발 · 인천공항 이동</h4></div>
                                <div class="relative"><div class="timeline-dot bg-blue-600 ring-blue-100"></div><h4 class="font-bold text-base text-slate-800">10:10 인천 출발 (대한항공 KE703)</h4><p class="text-slate-600 text-sm mt-1">나리타 국제공항 도착 · 입국 수속</p></div>
                                <div class="relative"><div class="timeline-dot bg-red-600 ring-red-100"></div><h4 class="font-bold text-base text-slate-800">아사쿠사 관음사 · 나카미세 견학</h4></div>
                                <div class="relative"><div class="timeline-dot bg-indigo-600 ring-indigo-100"></div><h4 class="font-bold text-base text-slate-800">오다이바(아쿠아시티) · 레인보우브릿지</h4></div>
                                <div class="relative"><div class="timeline-dot bg-slate-800 ring-slate-200"></div><h4 class="font-bold text-base text-slate-800">석식 후 호텔 휴식 · 자유시간</h4><p class="text-slate-600 text-sm mt-1">3성급 이상 호텔 (2인1실 기준)</p></div>
                            </div>
                        </div>"""

day2 = """                        <div id="day2" class="schedule-content hidden p-6 md:p-8 animate-fade-in-up">
                            <div class="flex items-center gap-4 mb-8 border-b pb-4 schedule-mobile-head">
                                <div class="bg-emerald-600 text-white text-xl font-bold w-12 h-12 rounded-xl flex items-center justify-center shrink-0">2일</div>
                                <div>
                                    <h3 class="font-bold text-xl text-slate-800">10.14(수) 하코네 · 도쿄 시내</h3>
                                    <span class="text-xs font-bold text-slate-500 bg-white px-2 py-1 rounded border border-slate-200 mt-2 inline-block">조·중·석: 협의예정</span>
                                </div>
                            </div>
                            <div class="relative border-l-2 border-slate-300 ml-4 pl-6 space-y-6">
                                <div class="relative"><div class="timeline-dot bg-slate-400 ring-slate-100"></div><h4 class="font-bold text-base text-slate-800">호텔 조식 후 이동</h4></div>
                                <div class="relative"><div class="timeline-dot bg-stone-600 ring-stone-100"></div><h4 class="font-bold text-base text-slate-800">오와쿠다니 · 하코네신사</h4></div>
                                <div class="relative"><div class="timeline-dot bg-cyan-600 ring-cyan-100"></div><h4 class="font-bold text-base text-slate-800">芦ノ湖 해적선 (元箱根港 14:40 → 桃源台)</h4></div>
                                <div class="relative"><div class="timeline-dot bg-violet-600 ring-violet-100"></div><h4 class="font-bold text-base text-slate-800">도쿄 이동 · 도쿄都청 전망대 관람</h4></div>
                                <div class="relative"><div class="timeline-dot bg-slate-800 ring-slate-200"></div><h4 class="font-bold text-base text-slate-800">석식 후 호텔 이동</h4></div>
                            </div>
                        </div>"""

day3 = """                        <div id="day3" class="schedule-content hidden p-6 md:p-8 animate-fade-in-up">
                            <div class="flex items-center gap-4 mb-6 border-b pb-4 schedule-mobile-head">
                                <div class="bg-pink-600 text-white text-xl font-bold w-12 h-12 rounded-xl flex items-center justify-center shrink-0">3일</div>
                                <div>
                                    <h3 class="font-bold text-xl text-slate-800">10.15(목) 도쿄 디즈니랜드</h3>
                                    <span class="text-xs font-bold text-slate-500 bg-white px-2 py-1 rounded border border-slate-200 mt-2 inline-block">조: 협의 / 중: 자유식(3,000엔) / 석: 협의</span>
                                </div>
                            </div>
                            <div class="relative border-l-2 border-slate-300 ml-4 pl-6 space-y-6">
                                <div class="relative"><div class="timeline-dot bg-pink-500 ring-pink-100"></div><h4 class="font-bold text-base text-slate-800">도쿄 디즈니랜드 입장 (1DAY 패스 포함)</h4><p class="text-slate-600 text-sm mt-1">중식 자유식 — 3,000엔 지급</p></div>
                                <div class="relative"><div class="timeline-dot bg-slate-800 ring-slate-200"></div><h4 class="font-bold text-base text-slate-800">석식 후 호텔 이동 · 휴식</h4></div>
                            </div>
                        </div>"""

day4 = """                        <div id="day4" class="schedule-content hidden p-6 md:p-8 animate-fade-in-up">
                            <div class="flex items-center gap-4 mb-8 border-b pb-4 schedule-mobile-head">
                                <div class="bg-teal-600 text-white text-xl font-bold w-12 h-12 rounded-xl flex items-center justify-center shrink-0">4일</div>
                                <div>
                                    <h3 class="font-bold text-xl text-slate-800">10.16(금) 귀국 · 학교 해산</h3>
                                    <span class="text-xs font-bold text-slate-500 bg-white px-2 py-1 rounded border border-slate-200 mt-2 inline-block">조·중: 협의 / 석: 협의</span>
                                </div>
                            </div>
                            <div class="relative border-l-2 border-slate-300 ml-4 pl-6 space-y-6">
                                <div class="relative"><div class="timeline-dot bg-slate-400 ring-slate-100"></div><h4 class="font-bold text-base text-slate-800">호텔 조식 · 체크아웃</h4></div>
                                <div class="relative"><div class="timeline-dot bg-amber-600 ring-amber-100"></div><h4 class="font-bold text-base text-slate-800">나리타 이온몰 · 개별 쇼핑 · 중식</h4></div>
                                <div class="relative"><div class="timeline-dot bg-blue-600 ring-blue-100"></div><h4 class="font-bold text-base text-slate-800">14:00 나리타 출발 (KE704) · 인천 도착(석식)</h4></div>
                                <div class="relative"><div class="timeline-dot bg-teal-600 ring-teal-100"></div><h4 class="font-bold text-base text-slate-800">학교 도착 후 해산</h4></div>
                            </div>
                        </div>"""

html = re.sub(
    r'<div id="day1" class="schedule-content[\s\S]*?<div id="day4" class="schedule-content hidden[\s\S]*?</div>\s*\n\s*</div>\s*\n\s*</div>\s*\n\s*</div>\s*\n\s*</section>',
    day1 + '\n\n                        ' + day2 + '\n\n                        ' + day3 + '\n\n                        ' + day4 + '\n                    </div>\n                </div>\n            </div>\n        </section>',
    html,
    count=1
)

print_table = """                <tbody>
                    <tr class="tm-day-divider">
                        <td class="tm-col-date">10/13<br><span style="font-weight:normal; font-size:10px;">학교<br>도쿄<br>KE703<br>10:10</span></td>
                        <td class="tm-col-desc">
                            <ul class="tm-desc-list">
                                <li>학교 출발 및 인천 공항 이동</li>
                                <li>항공 탑승 (KE703 10:10 예정) 및 <span class="tm-highlight">나리타 국제공항</span> 도착</li>
                                <li><span class="tm-highlight">아사쿠사 관음사</span> 및 나카미세 견학</li>
                                <li><span class="tm-highlight">오다이바(아쿠아시티), 레인보우브릿지</span></li>
                                <li>석식 후 호텔 휴식 및 자유시간</li>
                            </ul>
                            <hr class="tm-hotel-divider">
                            <div class="tm-hotel-info">HOTEL: 3성급 이상 호텔 [2인1실 기준]</div>
                        </td>
                        <td class="tm-col-meal"><div class="tm-meal-wrapper"><div class="tm-meal-simple">협의예정</div></div></td>
                    </tr>
                    <tr class="tm-day-divider">
                        <td class="tm-col-date">10/14<br><span style="font-weight:normal; font-size:10px;">도쿄<br>전용버스</span></td>
                        <td class="tm-col-desc">
                            <ul class="tm-desc-list">
                                <li>호텔 조식 후 이동</li>
                                <li><span class="tm-highlight">오와쿠다니</span> · <span class="tm-highlight">하코네신사</span></li>
                                <li>중식</li>
                                <li><span class="tm-highlight">芦ノ湖 해적선</span> (元箱根港 14:40출항 → 桃源台)</li>
                                <li>도쿄 이동 후 <span class="tm-highlight">도쿄都청 전망대</span> 관람 · 석식 · 호텔 이동</li>
                            </ul>
                            <hr class="tm-hotel-divider">
                            <div class="tm-hotel-info">HOTEL: 3성급 이상 호텔 [2인1실 기준]</div>
                        </td>
                        <td class="tm-col-meal"><div class="tm-meal-wrapper"><div class="tm-meal-simple">협의예정</div></div></td>
                    </tr>
                    <tr class="tm-day-divider">
                        <td class="tm-col-date">10/15<br><span style="font-weight:normal; font-size:10px;">도쿄<br>전용버스</span></td>
                        <td class="tm-col-desc">
                            <ul class="tm-desc-list">
                                <li>호텔 조식 후 이동</li>
                                <li><span class="tm-highlight">도쿄 디즈니랜드</span> 입장 (1DAY 패스 포함 / 중식 자유식 3,000엔 지급)</li>
                                <li>석식 후 호텔 이동 및 휴식</li>
                            </ul>
                            <hr class="tm-hotel-divider">
                            <div class="tm-hotel-info">HOTEL: 3성급 이상 호텔 [2인1실 기준]</div>
                        </td>
                        <td class="tm-col-meal"><div class="tm-meal-wrapper"><div class="tm-meal-simple">협의예정</div></div></td>
                    </tr>
                    <tr class="tm-day-divider">
                        <td class="tm-col-date">10/16<br><span style="font-weight:normal; font-size:10px;">도쿄<br>학교<br>KE704<br>14:00</span></td>
                        <td class="tm-col-desc">
                            <ul class="tm-desc-list">
                                <li>호텔 조식 및 체크아웃</li>
                                <li><span class="tm-highlight">나리타 이온몰</span> 도착 및 개별 쇼핑 · 중식</li>
                                <li>항공 탑승 (KE704 14:00 예정) 및 인천 공항 도착(석식)</li>
                                <li>학교 도착 후 해산</li>
                            </ul>
                        </td>
                        <td class="tm-col-meal"><div class="tm-meal-wrapper"><div class="tm-meal-simple">협의예정</div></div></td>
                    </tr>
                </tbody>"""

html = re.sub(r'<tbody>[\s\S]*?</tbody>\s*\n\s*</table>', print_table + '\n            </table>', html, count=1)

p.write_text(html, encoding='utf-8')
print('Tokyo 261013 guidebook updated:', len(html), 'bytes')
