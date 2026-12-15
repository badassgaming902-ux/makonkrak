import { createFileRoute } from '@tanstack/react-router'
import { page } from '@whop/cli/pages'
import { ArrowRight } from 'lucide-react'

const SITE_URL = 'https://makonkrak.whop.site'
const FREE = 'https://whop.com/checkout/ch_UCMbUsOPDWoedfS/'
const PROTOCOL = 'https://whop.com/checkout/ch_LgFXDShRzkuaRmg/'
const IG = 'https://instagram.com/itsmakonkrak'

const site = {
  week: [
    { what: 'Sleep', math: '8 × 7', h: '56' },
    { what: 'The job', math: '8 × 5', h: '40' },
    { what: 'Getting ready + commute', math: '2 × 5', h: '10' },
    { what: 'The lunch they don’t pay for', math: '0.5 × 5', h: '2.5' },
  ],
  exposes: [
    { n: '01', title: 'The salary', body: 'Sized to cover the month. Rarely sized to get you out of it.' },
    { n: '02', title: 'The schedule', body: 'Eight hours of work, plus the hours it takes to recover from them. What’s left is the part you’re too tired to use.' },
    { n: '03', title: 'The ladder', body: 'It rewards waiting. Next review, next year, next title. The wait is the product.' },
  ],
  cracks: [
    'The first scroll after you wake up',
    'The commute, if you’re not driving',
    'The lunch they don’t pay for',
    'After dinner, before the couch',
    'One weekend morning',
  ],
  faq: [
    {
      q: 'Will this make me money?',
      a: 'Nobody honest can promise that. Anyone who promises income from a PDF is selling the PDF. This gives you hours and a system for using them. The reps are yours. Not financial advice.',
    },
    { q: 'Do I have to quit my job?', a: 'No. Everything here is built to run in 20 minutes a day next to a 9-to-5. The job pays the bills while you build.' },
    { q: 'Where do I start?', a: 'The First Crack. It’s free, it takes 7 days, and day 7 tells you if you’re ready for the protocol.' },
    { q: 'Do I need to be good with AI?', a: 'No. Every prompt is copy and paste: fill in the [brackets], paste it into whichever AI chat you already use.' },
    { q: 'How do I get the PDFs?', a: 'Check out on Whop and they’re in your Whop account straight away. The Crack Protocol comes with The Krak Prompts as a second PDF.' },
    { q: 'Who is the thing in the suit?', a: 'THE KRAK. He wears their uniform. He found the cracks anyway. He doesn’t talk much.' },
  ],
}

export const Route = createFileRoute('/')({
  staticData: page('pg_1c62785c150e'),
  head: () => ({
    meta: [
      { title: 'Makonkrak: your 9-to-5 is a system. Build your own in the cracks.' },
      {
        name: 'description',
        content: 'Your 9-to-5 is a system built to keep you there. Makonkrak shows you how it works, and how to build your own system in the cracks of it.',
      },
      { property: 'og:title', content: 'Your 9-to-5 is a system. It was built to keep you there.' },
      { property: 'og:description', content: 'Start free: The First Crack. 7 days, 20 minutes a day.' },
      { property: 'og:image', content: `${SITE_URL}/img/og.jpg` },
      { property: 'og:url', content: SITE_URL },
      { name: 'twitter:card', content: 'summary_large_image' },
      { name: 'theme-color', content: '#0b0b0c' },
    ],
  }),
  component: Home,
})

function Home() {
  return (
    <div className="min-h-screen font-sans text-ink">
      <Header />
      <main>
        <Hero />
        <Week />
        <Expose />
        <Krak />
        <Cracks />
        <Path />
        <Faq />
        <Final />
      </main>
      <footer className="mx-auto flex max-w-6xl flex-col gap-2 px-6 py-10 text-sm text-muted sm:flex-row sm:justify-between">
        <span className="hand">© {new Date().getFullYear()} Makonkrak · <a href={IG} className="hover:text-ink">@itsmakonkrak</a></span>
        <span>Not financial advice. No income promised or implied. Stay cracked.</span>
      </footer>
    </div>
  )
}

function RedButton({ href, children }: { href: string; children: React.ReactNode }) {
  return (
    <a
      href={href}
      className="btn-red hand inline-flex min-h-13 items-center justify-center gap-2 whitespace-nowrap bg-red px-7 text-xl text-red-ink transition focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-red"
    >
      {children} <ArrowRight className="size-5" aria-hidden />
    </a>
  )
}

function GhostButton({ href, children }: { href: string; children: React.ReactNode }) {
  return (
    <a
      href={href}
      className="hand inline-flex min-h-13 items-center justify-center gap-2 whitespace-nowrap border-2 border-line px-7 text-xl hover:border-ink/50 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ink"
    >
      {children}
    </a>
  )
}

function Kicker({ children }: { children: React.ReactNode }) {
  return <p className="hand text-base tracking-[0.18em] text-muted">{children}</p>
}

function Header() {
  return (
    <header className="mx-auto flex max-w-6xl items-center justify-between px-6 py-5">
      <a href="/" className="hand flex items-center gap-3 text-xl tracking-[0.14em]">
        <img src="/img/logo.png" alt="" className="size-10 rounded-full border border-line" width={256} height={256} />
        <span>
          Makon<span className="marker">krak</span>
        </span>
      </a>
      <nav className="flex items-center gap-6 text-sm">
        <a href="#path" className="hand hidden text-base text-muted hover:text-ink sm:block">
          The path
        </a>
        <a href="#faq" className="hand hidden text-base text-muted hover:text-ink sm:block">
          FAQ
        </a>
        <a href={FREE} className="hand inline-flex min-h-11 items-center border-2 border-red px-4 text-base hover:bg-red">
          Free guide
        </a>
      </nav>
    </header>
  )
}

function CrackLine() {
  return (
    <svg className="crack pointer-events-none absolute top-0 left-[58%] hidden h-full w-16 md:block" viewBox="0 0 60 900" preserveAspectRatio="none" fill="none" aria-hidden>
      <path d="M30 0 L22 90 L38 170 L18 260 L34 330 L26 420 L44 500 L24 590 L36 680 L20 770 L32 900" stroke="#e3142a" strokeWidth="2" strokeLinejoin="round" />
    </svg>
  )
}

function Hero() {
  return (
    <section className="relative mx-auto grid max-w-6xl items-center gap-12 px-6 pt-8 pb-20 md:grid-cols-[1.15fr_1fr] md:pt-16">
      <CrackLine />
      <div className="relative">
        <Kicker>For people with a 9-to-5</Kicker>
        <h1 className="hand mt-5 text-5xl leading-[1.05] md:text-7xl">
          Your 9-to-5 is a system.
          <br />
          It was built to keep you <span className="marker">there.</span>
        </h1>
        <p className="mt-7 max-w-xl text-lg leading-relaxed text-ink/80">
          Makonkrak shows you how it works, and how to build your own system in the cracks of it. Twenty minutes a day. No quitting, no gurus.
        </p>
        <div className="mt-9 flex flex-col gap-3 sm:flex-row">
          <RedButton href={FREE}>Start free</RedButton>
          <GhostButton href="#path">See the protocol</GhostButton>
        </div>
      </div>
      <figure className="relative">
        <img
          src="/img/krak-hero.jpg"
          alt="THE KRAK: a cracked porcelain head with black eye sockets, in a black suit and tie"
          className="flicker mx-auto aspect-square w-full max-w-md border border-line object-cover"
          width={1080}
          height={1080}
        />
        <figcaption className="hand mt-3 text-center text-sm tracking-[0.2em] text-muted">The Krak</figcaption>
      </figure>
    </section>
  )
}

function Week() {
  return (
    <section className="border-y border-line bg-card/60">
      <div className="mx-auto grid max-w-6xl gap-12 px-6 py-20 md:grid-cols-2">
        <div>
          <Kicker>Do the math</Kicker>
          <h2 className="hand mt-4 text-4xl leading-tight md:text-5xl">
            The week they <span className="marker">sold</span> you.
          </h2>
          <p className="mt-5 max-w-md text-lg leading-relaxed text-ink/75">
            A week has 168 hours. Here’s a normal 9-to-5 one, including the parts nobody puts in the job description.
          </p>
          <p className="mt-5 max-w-md text-lg leading-relaxed text-ink/75">
            What’s left mostly goes on recovering from the rest. Every number here is arithmetic you can check.
          </p>
        </div>
        <div className="tilt-r">
          <table className="w-full border-collapse text-left">
            <thead>
              <tr className="hand text-sm tracking-[0.12em] text-muted">
                <th className="border-b-2 border-line py-3 font-normal">Where it goes</th>
                <th className="border-b-2 border-line py-3 font-normal">Math</th>
                <th className="border-b-2 border-line py-3 text-right font-normal">Hours</th>
              </tr>
            </thead>
            <tbody className="text-lg">
              {site.week.map((r) => (
                <tr key={r.what}>
                  <td className="border-b border-line py-3">{r.what}</td>
                  <td className="border-b border-line py-3 text-muted">{r.math}</td>
                  <td className="border-b border-line py-3 text-right">{r.h}</td>
                </tr>
              ))}
              <tr>
                <td className="hand py-4 text-xl">Left over</td>
                <td className="py-4 text-muted">168 − 108.5</td>
                <td className="marker py-4 text-right text-5xl">59.5</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>
  )
}

function Expose() {
  return (
    <section className="mx-auto max-w-6xl px-6 py-24">
      <Kicker>How it keeps you</Kicker>
      <h2 className="hand mt-4 max-w-3xl text-4xl leading-tight md:text-5xl">
        Nobody designed it to trap you. It just <span className="marker">works</span> that way.
      </h2>
      <div className="mt-12 grid gap-5 md:grid-cols-3">
        {site.exposes.map((e, i) => (
          <article key={e.n} className={`border-2 border-line bg-card p-8 ${i % 2 ? 'tilt-r' : 'tilt'}`}>
            <p className="marker text-4xl">{e.n}</p>
            <h3 className="hand mt-3 text-2xl">{e.title}</h3>
            <p className="mt-3 leading-relaxed text-ink/75">{e.body}</p>
          </article>
        ))}
      </div>
      <p className="hand mt-12 text-2xl text-ink/90">
        The enemy is the system. <span className="text-muted">Never the people stuck in it.</span>
      </p>
    </section>
  )
}

function Krak() {
  return (
    <section className="border-y border-line bg-black/40">
      <div className="mx-auto grid max-w-6xl items-center gap-12 px-6 py-20 md:grid-cols-[0.8fr_1.2fr]">
        <img
          src="/img/krak-full.jpg"
          alt="THE KRAK standing alone in a dark room, in a black suit"
          className="mx-auto h-[28rem] w-auto object-cover"
          width={400}
          height={1040}
          loading="lazy"
        />
        <div>
          <Kicker>Meet the face of it</Kicker>
          <h2 className="hand mt-4 text-4xl leading-tight md:text-5xl">
            He wears their suit.
            <br />
            He found the <span className="marker">cracks.</span>
          </h2>
          <p className="mt-6 max-w-lg text-lg leading-relaxed text-ink/75">
            THE KRAK is porcelain, cracked from the crown to the jaw. He shows up where he shouldn’t: the break room, the 6 a.m. inbox, the
            lunch they don’t pay for. He doesn’t talk much. He shows you the math.
          </p>
          <p className="mt-4 max-w-lg text-lg leading-relaxed text-ink/75">
            When his eyes go red, there’s something in the link in bio.
          </p>
          <a href={IG} className="hand mt-8 inline-block border-b-2 border-red pb-1 text-xl">
            Watch him on Instagram · @itsmakonkrak
          </a>
        </div>
      </div>
    </section>
  )
}

function Cracks() {
  return (
    <section className="mx-auto max-w-6xl px-6 py-24">
      <div className="grid gap-12 md:grid-cols-2">
        <div>
          <Kicker>Where the time hides</Kicker>
          <h2 className="hand mt-4 text-4xl leading-tight md:text-5xl">
            Five cracks most 9-to-5s <span className="marker">have.</span>
          </h2>
          <div className="mt-10 flex items-end gap-10">
            <div>
              <p className="marker text-7xl">20</p>
              <p className="mt-1 text-muted">minutes a day</p>
            </div>
            <div>
              <p className="hand text-7xl">121</p>
              <p className="mt-1 text-muted">hours a year (20 × 365 ÷ 60)</p>
            </div>
          </div>
        </div>
        <ol className="space-y-4">
          {site.cracks.map((c, i) => (
            <li key={c} className="flex items-baseline gap-5 border-b border-line pb-4">
              <span className="marker text-3xl">0{i + 1}</span>
              <span className="text-xl">{c}</span>
            </li>
          ))}
        </ol>
      </div>
    </section>
  )
}

function Path() {
  return (
    <section id="path" className="border-t border-line bg-card/50">
      <div className="mx-auto max-w-6xl px-6 py-24">
        <Kicker>The path · two steps</Kicker>
        <h2 className="hand mt-4 text-4xl leading-tight md:text-5xl">
          Find the crack. Then build <span className="marker">in it.</span>
        </h2>
        <div className="mt-14 grid gap-8 md:grid-cols-2">
          <article className="tilt flex flex-col border-2 border-line bg-paper p-8 md:p-10">
            <div className="flex items-start gap-6">
              <img src="/img/cover-first-crack.jpg" alt="The First Crack cover" className="w-28 border border-line" width={720} height={900} loading="lazy" />
              <div>
                <p className="hand text-sm tracking-[0.18em] text-muted">Step 1 · Free</p>
                <h3 className="hand mt-2 text-3xl">The First Crack</h3>
                <p className="mt-2 text-ink/75">7 days · 20 minutes a day · 10 pages</p>
              </div>
            </div>
            <ul className="mt-7 flex-1 space-y-3 text-ink/85">
              <li>The week they sold you: the 168-hour math</li>
              <li>The audit: where your free hours actually go</li>
              <li>The five cracks, and how to protect one</li>
              <li>3 copy-paste AI prompts for days 4 to 6</li>
              <li>Day 7: the test. Did the crack hold?</li>
            </ul>
            <div className="mt-8">
              <GhostButton href={FREE}>Get it free</GhostButton>
            </div>
          </article>
          <article className="tilt-r redline flex flex-col border-2 border-red bg-paper p-8 md:p-10">
            <div className="flex items-start gap-6">
              <img src="/img/cover-protocol.jpg" alt="The Crack Protocol cover" className="w-28 border border-line" width={720} height={900} loading="lazy" />
              <div>
                <p className="hand text-sm tracking-[0.18em] text-red">Step 2 · $19</p>
                <h3 className="hand mt-2 text-3xl">The Crack Protocol</h3>
                <p className="mt-2 text-ink/75">30 days · 20 minutes a day · 29 pages + 25 prompts</p>
              </div>
            </div>
            <ul className="mt-7 flex-1 space-y-3 text-ink/85">
              <li>
                <b className="text-ink">Time:</b> a week where every day has one job
              </li>
              <li>
                <b className="text-ink">Lane:</b> one audience, one problem, tested on real people
              </li>
              <li>
                <b className="text-ink">Signal:</b> the 6-part post, 8 honest hooks, 1 idea into 5 posts
              </li>
              <li>
                <b className="text-ink">Offer:</b> a free thing, a small thing, where to sell it
              </li>
              <li>
                <b className="text-ink">Run:</b> 4 numbers, the Saturday review, guru red flags
              </li>
              <li>A day-by-day 30-day plan + screenshot templates</li>
              <li>
                <b className="text-ink">Included:</b> The Krak Prompts, 25 copy-paste AI prompts
              </li>
            </ul>
            <div className="mt-8">
              <RedButton href={PROTOCOL}>Get the protocol · $19</RedButton>
            </div>
          </article>
        </div>
      </div>
    </section>
  )
}

function Faq() {
  return (
    <section id="faq" className="mx-auto max-w-3xl px-6 py-24">
      <Kicker>Questions</Kicker>
      <h2 className="hand mt-4 text-4xl">Before you ask.</h2>
      <div className="mt-10 divide-y divide-line border-y border-line">
        {site.faq.map((f) => (
          <details key={f.q} className="group py-5">
            <summary className="flex cursor-pointer list-none items-center justify-between gap-6 text-lg">
              {f.q}
              <span className="marker text-2xl transition group-open:rotate-45" aria-hidden>
                +
              </span>
            </summary>
            <p className="mt-3 leading-relaxed text-ink/75">{f.a}</p>
          </details>
        ))}
      </div>
    </section>
  )
}

function Final() {
  return (
    <section className="relative overflow-hidden border-t border-line">
      <div className="mx-auto grid max-w-6xl items-center gap-10 px-6 py-24 md:grid-cols-[1.2fr_0.8fr]">
        <div>
          <h2 className="hand text-5xl leading-tight md:text-6xl">
            Stay <span className="marker">cracked.</span>
          </h2>
          <p className="mt-5 max-w-lg text-lg text-ink/75">Start with 7 days and 20 minutes. It’s free. Day 7 tells you if you’re ready for more.</p>
          <div className="mt-9 flex flex-col gap-3 sm:flex-row">
            <RedButton href={FREE}>Start free</RedButton>
            <GhostButton href={PROTOCOL}>The protocol · $19</GhostButton>
          </div>
        </div>
        <img
          src="/img/krak-red.jpg"
          alt="THE KRAK with glowing red eyes"
          className="mx-auto w-full max-w-xs object-cover"
          width={600}
          height={900}
          loading="lazy"
        />
      </div>
    </section>
  )
}
