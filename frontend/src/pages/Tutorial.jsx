import { useState } from 'react'
import { Link } from 'react-router-dom'
import { PageHero } from '../components/ui'
import { LINKS } from '../lib/config'

const QUICK_STEPS = [
  {
    image: '/images/tutorial/login.jpg',
    alt: '로그인 화면 — 테스트 계정 선택 패널',
    title: '체험 계정으로 로그인',
    body: '회원가입 없이 바로 체험할 수 있습니다. 로그인 페이지의 QUICK DEMO 패널에서 "일반 사용자 체험" 또는 "테스트 관리자 로그인"을 누르면 계정이 자동 입력되고 바로 로그인됩니다.',
    points: ['일반 사용자 · 테스트 관리자 두 가지 체험 계정', '버튼 한 번으로 자동 입력 → 즉시 로그인', '주차 유도 · 내 차 찾기는 로그인 없이도 사용 가능'],
  },
  {
    image: '/images/tutorial/monitor.jpg',
    alt: '실시간 관제 화면 — 층별 주차 도면과 이벤트 관제',
    title: '실시간 관제 화면 둘러보기',
    body: '로그인하면 실시간 관제 화면이 열립니다. B1·B2층 주차 도면의 각 주차면이 빈 자리·점유·예약 상태로 실시간 갱신되고, 오른쪽에는 장기 주차·불법 주차·역주행 같은 이상 이벤트가 쌓입니다.',
    points: ['96면 주차 도면이 SSE 스트림으로 실시간 갱신', '장기 주차 · 불법 주차 · 역주행 이벤트 관제', '영상 분석 뷰에서 CCTV별 YOLO+ByteTrack 탐지 확인'],
  },
  {
    image: '/images/tutorial/guide.jpg',
    alt: '주차 유도 화면 — 추천 주차면과 진입 경로',
    title: '주차 유도로 빈 자리 안내받기',
    body: '주차 유도 페이지에서 주차면 유형(일반·장애인 전용·전기차 충전)과 층을 고르면 입구에서 가장 가까운 빈 자리를 추천하고, 도면 위에 진입 경로를 애니메이션으로 그려 줍니다.',
    points: ['주차면 유형 · 층 조건에 맞는 최적 추천', '입구(IN)부터 추천 주차면까지 유도선 표시', '추천 자리가 점유되면 자동으로 다시 추천'],
  },
  {
    image: '/images/tutorial/findcar.jpg',
    alt: '내 차 찾기 화면 — 차량 번호로 주차 위치 조회',
    title: '내 차 찾기로 주차 위치 확인',
    body: '내 차 찾기 페이지에서 차량 번호를 입력하면 번호판 인식(OCR) 결과를 바탕으로 주차 위치·입차 시각·주차 경과 시간을 보여 주고, 입구 기준 보행 동선을 도면에 표시합니다.',
    points: ['차량 번호 일부만 입력해도 조회 가능', '입차 시각 · 주차 경과 · 층/구역 표시', '테스트 차량 번호: 12가3456'],
  },
  {
    image: '/images/tutorial/reports.jpg',
    alt: '운영 리포트 화면 — 주차 운영 지표와 차트',
    title: '운영 리포트 · 관리자 화면',
    body: '운영 리포트는 최근 7일 주차 운영을 pandas·NumPy로 분석한 지표와 Gemini 기반 리포트를 보여 줍니다. 테스트 관리자로 로그인하면 관리자 콘솔(회원·이벤트·설정)을 읽기 전용으로 둘러볼 수 있습니다.',
    points: ['시간대별 입출차 · 혼잡도 · 회전율 지표', 'Gemini 기반 운영 리포트 (키 미설정 시 규칙 기반)', '테스트 관리자: 전체 조회 가능, 쓰기는 서버에서 차단'],
  },
]

const PIPELINE = [
  { icon: 'fa-video', label: 'CCTV 영상', desc: '주차장 카메라 채널' },
  { icon: 'fa-brain', label: 'AI 객체 탐지', desc: 'YOLO 차량·사람 탐지' },
  { icon: 'fa-route', label: '이동체 추적', desc: 'ByteTrack ID 추적' },
  { icon: 'fa-square-parking', label: '점유 판정', desc: 'ROI 겹침률 · 5프레임 다수결' },
  { icon: 'fa-tower-broadcast', label: '실시간 전송', desc: 'SSE 스트림 · 바뀐 면만' },
]

const TECH_HIGHLIGHTS = [
  {
    icon: 'fa-brain',
    title: 'AI 비전 파이프라인',
    body: 'YOLO 객체 탐지와 ByteTrack 추적으로 차량·사람을 식별하고, 주차면 ROI와의 겹침률이 0.35를 넘는 프레임이 5연속이면 점유로 확정합니다. 순간 오인식이 판정으로 번지지 않게 설계했습니다.',
  },
  {
    icon: 'fa-tower-broadcast',
    title: 'SSE 실시간 스트림',
    body: '상태가 바뀐 주차면만 Server-Sent Events로 밀어 넣어 도면·전광판·알림이 새로고침 없이 갱신됩니다. 추천 주차면이 점유되면 유도 화면이 스스로 다시 추천합니다.',
  },
  {
    icon: 'fa-shield-halved',
    title: '3중 권한 · 서버 최종 방어',
    body: '일반 사용자 · 테스트 관리자 · 관리자 세 단계 권한. 프런트 버튼 비활성은 편의일 뿐이고, 미들웨어가 테스트 관리자의 모든 쓰기 요청을 403으로 차단하는 것이 실제 방어선입니다.',
  },
  {
    icon: 'fa-eye-slash',
    title: '개인정보 보호 설계',
    body: '번호판·이메일은 관리자 화면에서도 마스킹해 표시하고, CCTV 탐지 박스는 번호판·얼굴 영역을 가립니다. 개인정보 운영방침 페이지에 처리 원칙을 공개했습니다.',
  },
  {
    icon: 'fa-rocket',
    title: 'CI/CD 자동 배포',
    body: 'main 푸시 한 번에 GitHub Actions가 백엔드·AI 테스트와 프런트 빌드를 검증하고, Render(백엔드)·Netlify(프런트)가 Git 연동으로 자동 배포됩니다.',
  },
  {
    icon: 'fa-layer-group',
    title: '풀스택 단일 저장소',
    body: 'React 19 + Vite + Tailwind v4 프런트엔드와 FastAPI 백엔드, AI 학습 코드까지 하나의 저장소. 백엔드 없이도 동작하는 Mock 모드로 프런트 단독 시연이 가능합니다.',
  },
]

const FAQS = [
  {
    q: '설치 없이 바로 써볼 수 있나요?',
    a: '네, 웹 서비스입니다. 주차 유도와 내 차 찾기는 로그인 없이 바로 사용할 수 있고, 실시간 관제·운영 리포트·관리자 화면은 로그인 페이지의 체험 계정 버튼 한 번으로 들어갈 수 있습니다.',
  },
  {
    q: '화면에 보이는 데이터는 실제 데이터인가요?',
    a: 'Netlify 데모는 브라우저 안에서 동작하는 Mock 데이터이고, 운영 서버(Render)는 주차 시뮬레이터가 생성하는 가상 데이터입니다. 실제 CCTV 연결 전 단계로, 화면의 점유 현황·이벤트·지표는 모두 시뮬레이션임을 화면에 표기하고 있습니다.',
  },
  {
    q: '테스트 관리자는 왜 수정이 안 되나요?',
    a: '공개된 체험 계정이라 관리자 화면 조회만 허용합니다. 생성·수정·삭제 요청은 프런트에서 막는 것과 별개로 서버 미들웨어가 403으로 일괄 차단하고, 번호판·이메일 같은 개인정보도 마스킹해 보여 줍니다.',
  },
  {
    q: '첫 접속이 가끔 느린 이유는?',
    a: '운영 서버는 무료 티어(Render)에서 동작해 일정 시간 요청이 없으면 잠듭니다. 첫 요청에 깨우는 시간이 수십 초 걸릴 수 있으며, 이후에는 정상 속도로 응답합니다.',
  },
  {
    q: '이 프로젝트의 코드를 볼 수 있나요?',
    a: 'GitHub에 전체 소스가 공개되어 있습니다. 프런트엔드·백엔드·AI 비전 파이프라인·CI/CD·배포 설정과 단계별 산출물 문서까지 모두 포함되어 있습니다.',
  },
]

function VideoSection() {
  const [playing, setPlaying] = useState(false)
  return (
    <section id="video" className="scroll-mt-24">
      <div className="card overflow-hidden !p-0">
        {playing ? (
          <video className="aspect-video w-full bg-ink-950" src="/video/tutorial-highlight.mp4" controls autoPlay playsInline />
        ) : (
          <button type="button" onClick={() => setPlaying(true)} className="group relative block aspect-video w-full" aria-label="데모 영상 재생">
            <img src="/video/tutorial-poster.png" alt="parkpick 데모 영상 미리보기" className="img-cover size-full" loading="lazy" />
            <span className="absolute inset-0 flex items-center justify-center bg-ink-950/30 transition group-hover:bg-ink-950/40">
              <span className="flex size-20 items-center justify-center rounded-full bg-sign-400 text-2xl text-ink-900 shadow-2xl transition group-hover:scale-110">
                <i className="fa-solid fa-play ml-1" />
              </span>
            </span>
          </button>
        )}
      </div>
      <p className="pp-caption mt-3 text-center">
        60초 하이라이트 — 실시간 관제부터 주차 유도·내 차 찾기까지 실제 동작을 녹화했습니다. 재생 버튼을 누를 때만 영상을 받아오므로 데이터를 아낄 수 있습니다.
      </p>
    </section>
  )
}

function StepCard({ step, index }) {
  const even = index % 2 === 0
  return (
    <div className={`flex flex-col gap-6 lg:items-center lg:gap-10 ${even ? 'lg:flex-row' : 'lg:flex-row-reverse'}`}>
      <div className="lg:w-1/2">
        <div className="card overflow-hidden !p-0">
          <img src={step.image} alt={step.alt} className="aspect-[16/10] w-full object-cover object-top" loading="lazy" />
        </div>
      </div>
      <div className="lg:w-1/2">
        <div className="flex items-center gap-3">
          <span className="flex size-10 shrink-0 items-center justify-center rounded-full bg-sign-400 font-heading text-lg font-bold text-ink-900">{index + 1}</span>
          <h3 className="pp-h3">{step.title}</h3>
        </div>
        <p className="mt-4 leading-relaxed text-slate-600 dark:text-slate-300">{step.body}</p>
        <ul className="mt-4 space-y-2">
          {step.points.map((point) => (
            <li key={point} className="flex items-start gap-2 text-sm text-slate-600 dark:text-slate-300">
              <i className="fa-solid fa-circle-check mt-0.5 shrink-0 text-emerald-600" />
              {point}
            </li>
          ))}
        </ul>
      </div>
    </div>
  )
}

function Faq() {
  const [open, setOpen] = useState(0)
  return (
    <div className="space-y-3">
      {FAQS.map((faq, i) => (
        <div key={faq.q} className="card overflow-hidden !p-0">
          <button type="button" onClick={() => setOpen(open === i ? -1 : i)} aria-expanded={open === i} className="flex w-full items-center justify-between gap-4 px-5 py-4 text-left">
            <span className="flex items-center gap-3 font-semibold text-slate-900 dark:text-white">
              <i className="fa-solid fa-circle-question shrink-0 text-brand-500" />
              {faq.q}
            </span>
            <i className={`fa-solid fa-chevron-down shrink-0 text-slate-400 transition ${open === i ? 'rotate-180' : ''}`} />
          </button>
          {open === i && <p className="border-t border-slate-100 px-5 py-4 text-sm leading-relaxed text-slate-600 dark:border-slate-700 dark:text-slate-300">{faq.a}</p>}
        </div>
      ))}
    </div>
  )
}

export default function Tutorial() {
  return (
    <>
      <PageHero image="entrance" eyebrow="HOW TO USE" icon="fa-graduation-cap" title="활용 가이드"
        desc="parkpick은 CCTV 영상을 AI가 분석해 빈 자리를 찾아주는 주차 관제·유도 플랫폼입니다. 설치 없이 체험 계정 하나로 모든 기능을 사용해 볼 수 있습니다.">
        <Link to="/login" className="btn-sign"><i className="fa-solid fa-bolt" /> 지금 바로 체험하기</Link>
        <a href="#video" className="btn-glass"><i className="fa-solid fa-play" /> 데모 영상 보기</a>
      </PageHero>

      <div className="container-pp space-y-20 py-12">
        <nav className="flex flex-wrap items-center justify-center gap-2" aria-label="가이드 목차">
          {[
            ['#video', '데모 영상'],
            ['#quickstart', '빠른 시작'],
            ['#how-it-works', '작동 원리'],
            ['#engineering', '기술 하이라이트'],
            ['#faq', 'FAQ'],
          ].map(([href, label]) => (
            <a key={href} href={href} className="rounded-full border border-slate-200 bg-white px-4 py-1.5 text-sm font-medium text-slate-600 transition hover:border-sign-400 hover:text-slate-900 dark:border-slate-700 dark:bg-ink-800 dark:text-slate-300 dark:hover:text-white">
              {label}
            </a>
          ))}
        </nav>

        <VideoSection />

        {/* 빠른 시작 */}
        <section id="quickstart" className="scroll-mt-24">
          <div className="mb-10 text-center">
            <p className="pp-eyebrow">Quick Start</p>
            <h2 className="pp-h2 mt-2">입차부터 출차까지, 다섯 단계</h2>
            <p className="mx-auto mt-3 max-w-xl text-slate-500 dark:text-slate-400">체험 계정으로 로그인한 뒤 이 순서대로 둘러보면 parkpick의 전체 흐름을 확인할 수 있습니다.</p>
          </div>
          <div className="space-y-14">
            {QUICK_STEPS.map((step, i) => (
              <StepCard key={step.title} step={step} index={i} />
            ))}
          </div>
        </section>

        {/* 작동 원리 */}
        <section id="how-it-works" className="scroll-mt-24">
          <div className="card bg-ink-950 p-8 !text-white sm:p-10">
            <div className="mb-8 text-center">
              <p className="pp-eyebrow !text-sign-400">How It Works</p>
              <h2 className="pp-h2 mt-2 !text-white">카메라 영상에서 빈 자리까지, 다섯 단계</h2>
            </div>
            <ol className="grid gap-4 sm:grid-cols-2 lg:grid-cols-5">
              {PIPELINE.map((step, i) => (
                <li key={step.label} className="relative rounded-2xl bg-white/5 p-5 text-center ring-1 ring-white/10">
                  <span className="absolute left-3 top-3 font-heading text-xs font-bold text-sign-400">{String(i + 1).padStart(2, '0')}</span>
                  <span className="mx-auto flex size-12 items-center justify-center rounded-xl bg-sign-400/15 text-xl text-sign-400">
                    <i className={`fa-solid ${step.icon}`} />
                  </span>
                  <p className="mt-3 font-semibold">{step.label}</p>
                  <p className="mt-1 text-xs text-slate-300">{step.desc}</p>
                </li>
              ))}
            </ol>
            <p className="mt-8 text-center text-sm leading-relaxed text-slate-300">
              한 프레임의 판정을 그대로 믿지 않습니다 — <strong className="text-sign-400">주차면 ROI와의 겹침률이 임계값을 넘는 프레임이 연속으로 확인될 때만</strong> 점유 상태를 바꿉니다.
              이 다수결 판정이 순간 오인식을 걸러 내는 핵심 설계입니다.
            </p>
          </div>
        </section>

        {/* 기술 하이라이트 */}
        <section id="engineering" className="scroll-mt-24">
          <div className="mb-10 text-center">
            <p className="pp-eyebrow">Engineering</p>
            <h2 className="pp-h2 mt-2">기술 하이라이트</h2>
            <p className="mx-auto mt-3 max-w-xl text-slate-500 dark:text-slate-400">
              이 서비스는 프로토타입이 아니라 실제 배포 파이프라인 위에서 동작합니다. 화면 뒤에서 일어나는 일들입니다.
            </p>
          </div>
          <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
            {TECH_HIGHLIGHTS.map((item) => (
              <div key={item.title} className="card p-6">
                <span className="flex size-11 items-center justify-center rounded-xl bg-brand-50 text-lg text-brand-600 dark:bg-brand-900/40 dark:text-brand-300">
                  <i className={`fa-solid ${item.icon}`} />
                </span>
                <h3 className="mt-4 font-bold text-slate-900 dark:text-white">{item.title}</h3>
                <p className="mt-2 text-sm leading-relaxed text-slate-600 dark:text-slate-300">{item.body}</p>
              </div>
            ))}
          </div>
          <div className="card mt-6 flex flex-col items-center gap-4 border-sign-400/30 bg-sign-400/10 p-6 text-center sm:flex-row sm:text-left">
            <span className="flex size-12 shrink-0 items-center justify-center rounded-xl bg-ink-900 text-xl text-sign-400">
              <i className="fa-brands fa-github" />
            </span>
            <div className="flex-1">
              <h3 className="font-bold text-slate-900 dark:text-white">전체 소스 코드와 배포 로그가 공개되어 있습니다</h3>
              <p className="mt-1 text-sm text-slate-600 dark:text-slate-300">
                저장소의 README와 docs/에 AI 파이프라인, 권한 설계, 트러블슈팅, 단계별 산출물까지 문서화되어 있습니다.
              </p>
            </div>
            <a href={LINKS.github} target="_blank" rel="noreferrer" className="btn-primary shrink-0">
              GitHub 저장소 <i className="fa-solid fa-arrow-right" />
            </a>
          </div>
        </section>

        {/* 주의사항 + FAQ */}
        <section id="faq" className="scroll-mt-24">
          <div className="mb-8 text-center">
            <p className="pp-eyebrow">FAQ</p>
            <h2 className="pp-h2 mt-2">자주 묻는 질문</h2>
          </div>
          <div className="card mb-6 flex items-start gap-3 border-amber-200 bg-amber-50 p-5 dark:border-amber-900 dark:bg-amber-950/40">
            <i className="fa-solid fa-triangle-exclamation mt-0.5 shrink-0 text-amber-600" />
            <div className="text-sm leading-relaxed text-amber-900 dark:text-amber-200">
              <strong className="font-semibold">시연 환경 안내</strong> — 화면의 주차 현황·이벤트·지표는 모두 시뮬레이터가 생성하는 가상 데이터입니다.
              운영 서버는 무료 티어에서 동작해 첫 접속 시 깨우는 시간이 걸릴 수 있으며, 공개 테스트 계정에는 개인 정보를 입력하지 말아 주세요.
            </div>
          </div>
          <Faq />
        </section>

        {/* 마무리 CTA */}
        <section className="card bg-ink-950 p-10 text-center !text-white">
          <i className="fa-solid fa-square-parking text-3xl text-sign-400" />
          <h2 className="pp-h2 mt-4 !text-white">이제 직접 해볼 차례입니다</h2>
          <p className="mx-auto mt-3 max-w-lg text-sm leading-relaxed text-slate-300">
            체험 계정으로 로그인하고 실시간 관제를 열어 보세요. 빈 자리가 생기고 사라지는 것이 실시간으로 갱신되는 것을 확인할 수 있습니다.
          </p>
          <div className="mt-7 flex flex-wrap items-center justify-center gap-3">
            <Link to="/login" className="btn-sign"><i className="fa-solid fa-bolt" /> 체험 시작하기</Link>
            <Link to="/guide" className="btn-glass"><i className="fa-solid fa-location-arrow" /> 주차 유도로 바로 가기</Link>
          </div>
        </section>
      </div>
    </>
  )
}
