import { createFileRoute } from '@tanstack/react-router'
import { page } from '@whop/cli/pages'
import { ArrowRight, Check } from 'lucide-react'

const SITE_URL = 'https://makonkrak.whop.site'
const STARTER = 'https://whop.com/checkout/ch_Iwtdv9age53KpSb/'
const SYSTEM = 'https://whop.com/checkout/ch_1UaxQ83kfSdngN1/'

const site = {
  hero: {
    eyebrow: 'For people with a 9-to-5 and a notes app full of ideas',
    headline: "You don't need more time. You need a system.",
    body: 'Build a side business in 20 minutes a day. No gurus, no 5 a.m. routine, no $2,000 course. One system, one page at a time.',
  },
  math: [
    { n: '20', label: 'minutes a day' },
    { n: '121', label: 'hours a year (20 × 365 ÷ 60)' },
    { n: '3', label: 'full 40-hour work weeks, without quitting anything' },
  ],
  familiar: [
    { title: 'The notes app graveyard', body: 'Forty ideas, zero started. Each one sounded great at 1 a.m.' },
    { title: 'Four lanes at 10%', body: 'A TikTok, a newsletter, a store and a course idea. None of them moving.' },
    { title: 'The guru with the car', body: 'The Lambo is in the thumbnail. The profit and loss statement never is.' },
    { title: 'Same DM, 40 times', body: 'Your evening goes on answering the same five questions by hand.' },
    { title: 'Quit at week three', body: 'The numbers were small, so you stopped. Small was normal.' },
  ],
  reels: [
    { image: '/img/reel-20-minutes.jpg', caption: '20 minutes a day is 3 full work weeks a year' },
    { image: '/img/reel-red-flags.jpg', caption: '3 red flags your mentor is farming you' },
    { image: '/img/reel-automated.jpg', caption: "Passive income isn't passive. It's automated." },
  ],
  steps: [
    { title: 'Find 20 minutes', body: 'One slot, same time, same place. Name it out loud and put it in your calendar.' },
    { title: 'Pick one lane', body: 'One audience, one problem, one platform. Test it on real people before you build anything.' },
    { title: 'Run the content engine', body: 'An Idea Bank, a 6-part post and 1 idea cut into 5 formats. You never start from a blank page.' },
    { title: 'Build a small offer', body: 'A free thing and a $10 to $30 thing. Delivered automatically, priced as an easy yes.' },
    { title: 'Track 4 numbers', body: 'Shares per 1,000 views, follows, clicks, sales. Every Saturday: keep, kill or double.' },
  ],
  products: [
    {
      tag: 'Free',
      name: 'Krak Starter',
      cover: '/img/cover-starter.jpg',
      body: '5 copy-paste AI prompts, run in order: find your 20 minutes, clear your plate, pick your lane, write your first post, review the week.',
      includes: ['5 prompts, real selectable text', 'Works in ChatGPT, Claude or Gemini', 'Fill the [brackets], copy, paste'],
      href: STARTER,
      cta: 'Get it free',
    },
    {
      tag: '$12',
      name: 'The Krak System',
      cover: '/img/cover-system.jpg',
      body: 'The full 29-page guide for building a side business around a 9-to-5, plus all 25 prompts as a bonus.',
      includes: [
        'The one-lane method and the 3-people test',
        'The 6-part post, 8 honest hooks, 1 idea → 5 posts',
        'The offer ladder, pricing, where to sell',
        'A day-by-day 30-day plan',
        'Screenshot-ready templates',
        'Bonus: the Krak Prompt Pack, 25 AI prompts',
      ],
      href: SYSTEM,
      cta: 'Get The Krak System',
    },
  ],
  faq: [
    {
      q: 'Will this make me money?',
      a: "Nobody honest can promise that, and anyone who promises income from a PDF is selling the PDF. This gives you a system and a 30-day plan. The reps are yours. Not financial advice.",
    },
    { q: 'I only have 20 minutes a day. Is that enough?', a: 'It is what the whole system is built around. Every page ends with one action you can do in under 20 minutes.' },
    { q: 'Do I need to be good with AI?', a: 'No. Every prompt is copy and paste: fill in the [brackets] and paste it into whichever AI chat you already use.' },
    { q: 'How do I get the PDFs?', a: 'Check out on Whop and they are in your Whop account straight away. The Krak System comes with the full prompt pack as a second PDF.' },
    { q: 'Why only $12?', a: 'It should be an easy yes. A short system you actually use beats a $2,000 course you never finish.' },
  ],
}

export const Route = createFileRoute('/')({
  staticData: page('pg_1c62785c150e'),
  head: () => ({
    meta: [
      { title: 'Makonkrak: build a side business in 20 minutes a day' },
      { name: 'description', content: site.hero.body },
      { property: 'og:title', content: site.hero.headline },
      { property: 'og:description', content: 'Side business systems for people with a 9-to-5. No gurus.' },
      { property: 'og:image', content: `${SITE_URL}/img/hero-prompt.jpg` },
      { property: 'og:url', content: SITE_URL },
      { name: 'twitter:card', content: 'summary_large_image' },
    ],
  }),
  component: Home,
})

function Home() {
  return (
    <div className="min-h-screen bg-paper font-sans text-ink">
      <Header />
      <main>
        <Hero />
        <MathBand />
        <Familiar />
        <Reels />
        <Steps />
        <Products />
        <Faq />
        <FinalCta />
      </main>
      <footer className="mx-auto flex max-w-6xl flex-col gap-2 px-6 py-10 text-sm text-muted sm:flex-row sm:justify-between">
        <span>© {new Date().getFullYear()} Makonkrak</span>
        <span>Not financial advice. No income promised. Stay cracked.</span>
      </footer>
    </div>
  )
}

function PrimaryButton({ href, children }: { href: string; children: React.ReactNode }) {
  return (
    <a
      href={href}
      className="btn-glow inline-flex min-h-12 items-center justify-center gap-2 rounded-card bg-accent px-6 font-semibold text-accent-ink transition focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent"
    >
      {children} <ArrowRight className="size-4" aria-hidden />
    </a>
  )
}

function Header() {
  return (
    <header className="mx-auto flex max-w-6xl items-center justify-between px-6 py-5">
      <a href="/" className="flex items-center gap-3 font-display text-lg font-bold tracking-[0.08em] uppercase">
        <img src="/img/logo.png" alt="" className="size-9 rounded-full border border-line" />
        Makonkrak
      </a>
      <nav className="flex items-center gap-7 text-sm">
        <a href="#system" className="hidden text-muted hover:text-ink sm:block">
          The system
        </a>
        <a href="#faq" className="hidden text-muted hover:text-ink sm:block">
          FAQ
        </a>
        <a href={STARTER} className="inline-flex min-h-11 items-center gap-2 rounded-card border border-line px-4 font-semibold hover:border-ink/40">
          Free prompts
        </a>
      </nav>
    </header>
  )
}

function Crack() {
  return (
    <svg className="crack mt-8 h-8 w-64" viewBox="0 0 260 32" fill="none" aria-hidden>
      <path
        d="M2 16 L60 14 L78 4 L96 26 L120 12 L150 18 L170 6 L188 22 L258 16"
        stroke="white"
        strokeWidth="3"
        strokeLinejoin="round"
        style={{ filter: 'drop-shadow(0 0 6px rgba(255,255,255,.8))' }}
      />
    </svg>
  )
}

function Hero() {
  return (
    <section className="mx-auto grid max-w-6xl items-center gap-12 px-6 pt-6 pb-20 md:grid-cols-[1.25fr_1fr] md:pt-14 md:pb-28">
      <div>
        <p className="text-sm font-semibold tracking-[0.14em] text-muted uppercase">{site.hero.eyebrow}</p>
        <h1 className="glow-text mt-5 font-display text-5xl leading-[1.02] font-extrabold tracking-tight text-balance md:text-7xl">
          {site.hero.headline}
        </h1>
        <Crack />
        <p className="mt-6 max-w-lg text-lg leading-relaxed text-pretty text-muted">{site.hero.body}</p>
        <div className="mt-10 flex flex-wrap items-center gap-x-6 gap-y-4">
          <PrimaryButton href={STARTER}>Get 5 free AI prompts</PrimaryButton>
          <a href="#system" className="inline-flex min-h-11 items-center gap-1 font-semibold underline decoration-line underline-offset-4 hover:decoration-ink">
            See The Krak System
          </a>
        </div>
      </div>
      <img
        src="/img/hero-prompt.jpg"
        alt="A glowing stick figure at a desk under a white card holding an AI prompt that sorts a to-do list."
        className="glow-box mx-auto aspect-9/16 w-full max-w-sm rounded-card border border-line object-cover"
        width={720}
        height={1280}
      />
    </section>
  )
}

function MathBand() {
  return (
    <section className="border-y border-line bg-card">
      <div className="mx-auto grid max-w-6xl gap-10 px-6 py-14 sm:grid-cols-3">
        {site.math.map((m) => (
          <div key={m.label}>
            <p className="glow-text font-display text-6xl font-extrabold tracking-tight tabular-nums md:text-7xl">{m.n}</p>
            <p className="mt-2 text-muted">{m.label}</p>
          </div>
        ))}
      </div>
    </section>
  )
}

function Familiar() {
  return (
    <section>
      <div className="mx-auto grid max-w-6xl gap-10 px-6 py-20 md:grid-cols-[1fr_1.4fr] md:py-28">
        <div>
          <h2 className="font-display text-4xl leading-tight font-bold tracking-tight text-balance md:text-5xl">Sound familiar?</h2>
          <p className="mt-5 max-w-sm text-lg text-muted">You don't have a motivation problem. You have no system, and too many people selling you theirs.</p>
        </div>
        <ul className="divide-y divide-line border-y border-line">
          {site.familiar.map((item) => (
            <li key={item.title} className="py-5">
              <p className="text-lg font-semibold">{item.title}</p>
              <p className="mt-1 text-muted">{item.body}</p>
            </li>
          ))}
        </ul>
      </div>
    </section>
  )
}

function Reels() {
  return (
    <section className="bg-card">
      <div className="mx-auto max-w-6xl px-6 py-20 md:py-28">
        <h2 className="max-w-xl font-display text-4xl font-bold tracking-tight text-balance md:text-5xl">
          Short reels. Simple math. No guru energy.
        </h2>
        <div className="mt-12 grid gap-6 sm:grid-cols-3">
          {site.reels.map((reel) => (
            <figure key={reel.caption}>
              <img
                src={reel.image}
                alt=""
                className="aspect-9/16 w-full rounded-card border border-line object-cover"
                width={720}
                height={1280}
                loading="lazy"
              />
              <figcaption className="mt-3 font-semibold">{reel.caption}</figcaption>
            </figure>
          ))}
        </div>
      </div>
    </section>
  )
}

function Steps() {
  return (
    <section className="mx-auto max-w-6xl px-6 py-20 md:py-28">
      <p className="text-sm font-semibold tracking-[0.14em] text-muted uppercase">The Krak System, in five lines</p>
      <h2 className="mt-3 max-w-2xl font-display text-4xl font-bold tracking-tight text-balance md:text-5xl">
        20 minutes a day, one job per day
      </h2>
      <ol className="mt-12 grid gap-x-12 md:grid-cols-2">
        {site.steps.map((step, index) => (
          <li key={step.title} className="flex gap-6 border-t border-line py-7">
            <span className="glow-text font-display text-2xl font-bold tabular-nums">{String(index + 1).padStart(2, '0')}</span>
            <div>
              <h3 className="text-lg font-semibold">{step.title}</h3>
              <p className="mt-1 text-muted">{step.body}</p>
            </div>
          </li>
        ))}
      </ol>
    </section>
  )
}

function Products() {
  return (
    <section id="system" className="scroll-mt-6 border-t border-line">
      <div className="mx-auto max-w-6xl px-6 py-20 md:py-28">
        <h2 className="font-display text-4xl font-bold tracking-tight md:text-5xl">Start free. Go all in for $12.</h2>
        <p className="mt-4 max-w-xl text-lg text-muted">Two PDFs, built for your phone. Yours straight after checkout.</p>
        <div className="mt-12 grid gap-6 md:grid-cols-2">
          {site.products.map((product) => {
            const paid = product.tag !== 'Free'
            return (
              <article key={product.name} className={`flex flex-col rounded-card border bg-card p-8 md:p-10 ${paid ? 'glow-box border-ink/70' : 'border-line'}`}>
                <div className="flex items-start justify-between gap-6">
                  <div>
                    <span className="font-display text-5xl font-extrabold">{product.tag}</span>
                    <h3 className="mt-5 font-display text-2xl font-bold tracking-tight">{product.name}</h3>
                  </div>
                  <img src={product.cover} alt={`${product.name} cover`} className="w-24 rounded-md border border-line md:w-28" width={720} height={900} loading="lazy" />
                </div>
                <p className="mt-3 text-muted">{product.body}</p>
                <ul className="mt-6 flex-1 space-y-3">
                  {product.includes.map((item) => (
                    <li key={item} className="flex gap-3">
                      <Check className="mt-0.5 size-5 shrink-0" aria-hidden />
                      {item}
                    </li>
                  ))}
                </ul>
                <a
                  href={product.href}
                  className={`mt-8 inline-flex min-h-12 items-center justify-center gap-2 rounded-card font-semibold transition focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent ${paid ? 'btn-glow bg-accent text-accent-ink' : 'border border-line hover:border-ink/40'}`}
                >
                  {product.cta}
                  <ArrowRight className="size-4" aria-hidden />
                </a>
              </article>
            )
          })}
        </div>
      </div>
    </section>
  )
}

function Faq() {
  return (
    <section id="faq" className="mx-auto max-w-3xl scroll-mt-6 px-6 pb-20 md:pb-28">
      <h2 className="font-display text-4xl font-bold tracking-tight">Questions</h2>
      <div className="mt-8 divide-y divide-line border-y border-line">
        {site.faq.map((item) => (
          <details key={item.q} className="group py-5">
            <summary className="flex min-h-11 cursor-pointer list-none items-center justify-between gap-6 text-lg font-semibold">
              {item.q}
              <span className="text-2xl text-muted transition group-open:rotate-45" aria-hidden>
                +
              </span>
            </summary>
            <p className="mt-3 max-w-prose text-muted">{item.a}</p>
          </details>
        ))}
      </div>
    </section>
  )
}

function FinalCta() {
  return (
    <section className="border-t border-line bg-card">
      <div className="mx-auto flex max-w-6xl flex-col items-start gap-8 px-6 py-20 md:flex-row md:items-center md:justify-between">
        <h2 className="glow-text max-w-xl font-display text-4xl font-extrabold tracking-tight text-balance md:text-5xl">
          You don't need permission. You need 20 minutes.
        </h2>
        <div className="flex flex-wrap gap-4">
          <PrimaryButton href={STARTER}>Get 5 free AI prompts</PrimaryButton>
          <a href={SYSTEM} className="inline-flex min-h-12 items-center justify-center gap-2 rounded-card border border-line px-6 font-semibold hover:border-ink/40">
            The Krak System · $12
          </a>
        </div>
      </div>
    </section>
  )
}
