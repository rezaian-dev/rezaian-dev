import { ArrowUp, Mail, MapPin, Send } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Github, Linkedin } from "@/components/shared/BrandIcons";
import TehranClock from "@/components/shared/TehranClock";
import { links, type Content, type Locale } from "@/data/content";

// 🔻 Refined footer — brand, quick links, icon-only social contact and back-to-top
export default function Footer({ c, locale }: { c: Content; locale: Locale }) {
  const f = c.footer;
  const year =
    locale === "fa"
      ? new Intl.DateTimeFormat("fa-IR", { year: "numeric" }).format(new Date())
      : new Date().getFullYear();
  const socials = [
    { href: links.github, icon: Github, label: "GitHub" },
    { href: links.linkedin, icon: Linkedin, label: "LinkedIn" },
    { href: links.telegram, icon: Send, label: "Telegram" },
    // Email stays available through an accessible mail link — never as visible address text.
    { href: `mailto:${links.email}`, icon: Mail, label: c.ui.sendEmail },
  ];

  const sectionTitle = (title: string) => (
    <div className="flex items-center gap-2.5">
      <span className="h-px w-5 bg-gradient-to-r from-brand to-transparent" aria-hidden="true" />
      <p className="text-[11px] font-semibold tracking-[0.18em] text-brand uppercase">{title}</p>
    </div>
  );

  return (
    <footer className="relative mt-12 overflow-hidden md:mt-16">
      {/* ✨ Soft brand light and a precise top rule */}
      <div
        className="pointer-events-none absolute inset-x-0 top-0 h-px bg-gradient-to-r from-transparent via-brand/70 to-transparent"
        aria-hidden="true"
      />
      <div
        className="pointer-events-none absolute -bottom-48 left-1/2 h-96 w-[64rem] -translate-x-1/2 rounded-full bg-brand/12 blur-[120px]"
        aria-hidden="true"
      />

      <div className="relative mx-auto max-w-6xl px-4 pb-8 pt-10 md:px-6 md:pt-14">
        <div className="grid gap-8 md:grid-cols-2 lg:grid-cols-[1.35fr_0.8fr_1fr] lg:gap-10">
          {/* 🏷️ Brand */}
          <div className="md:col-span-2 lg:col-span-1">
            <a
              href="#top"
              className="group inline-flex items-center gap-3 rounded-2xl focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring/60"
            >
              <span className="grid size-12 place-items-center rounded-2xl bg-gradient-to-br from-brand via-brand to-brand-2 text-sm font-black tracking-tight text-white shadow-lg shadow-brand/25 transition-transform duration-300 group-hover:-translate-y-0.5">
                MR
              </span>
              <span>
                <span className="block text-lg font-bold text-foreground">{c.hero.name}</span>
                <span className="ltr mt-0.5 block text-xs font-medium text-muted-foreground">
                  {c.hero.role}
                </span>
              </span>
            </a>
            <p className="mt-5 max-w-md text-sm leading-7 text-muted-foreground">{f.tagline}</p>

            <div className="mt-6 flex flex-wrap items-center gap-2.5 text-xs">
              <span className="inline-flex items-center gap-2 rounded-full border border-border/80 bg-card/60 px-3 py-1.5 text-foreground shadow-sm">
                <span className="relative flex size-2" aria-hidden="true">
                  <span className="absolute inline-flex size-full animate-ping rounded-full bg-emerald-400 opacity-75" />
                  <span className="relative inline-flex size-2 rounded-full bg-emerald-500" />
                </span>
                {f.status}
              </span>
              <span className="inline-flex items-center gap-2 rounded-full border border-border/80 bg-card/60 px-3 py-1.5 text-muted-foreground shadow-sm">
                <MapPin className="size-3.5" aria-hidden="true" />
                {c.hero.location}
              </span>
              <TehranClock label={f.localTime} locale={locale} />
            </div>
          </div>

          {/* 🔗 Quick links */}
          <nav aria-label={f.navTitle}>
            {sectionTitle(f.navTitle)}
            <ul className="mt-5 grid grid-cols-2 gap-x-4 gap-y-3 md:grid-cols-1">
              {c.nav.map((item) => (
                <li key={item.href}>
                  <a
                    href={item.href}
                    className="group inline-flex items-center gap-2 rounded-md text-sm text-muted-foreground transition-colors hover:text-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring/60"
                  >
                    <span
                      className="h-px w-3 bg-border transition-all duration-300 group-hover:w-5 group-hover:bg-brand"
                      aria-hidden="true"
                    />
                    {item.label}
                  </a>
                </li>
              ))}
            </ul>
          </nav>

          {/* 📬 Connect — icon-only links keep the email address out of the visible UI */}
          <div>
            {sectionTitle(f.connectTitle)}
            <ul className="mt-5 flex flex-wrap gap-2.5" aria-label={f.connectTitle}>
              {socials.map(({ href, icon: Icon, label }) => (
                <li key={label}>
                  <a
                    href={href}
                    target={href.startsWith("http") ? "_blank" : undefined}
                    rel={href.startsWith("http") ? "noopener noreferrer" : undefined}
                    aria-label={label}
                    title={label}
                    className="group grid size-11 place-items-center rounded-2xl border border-border/80 bg-card/60 text-muted-foreground shadow-sm transition-all duration-300 hover:-translate-y-1 hover:border-brand/50 hover:bg-brand/10 hover:text-brand hover:shadow-lg hover:shadow-brand/15 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring/60"
                  >
                    <Icon className="size-[18px]" aria-hidden="true" />
                  </a>
                </li>
              ))}
            </ul>
          </div>
        </div>

        {/* ⚖️ Bottom bar */}
        <div className="mt-8 overflow-hidden rounded-2xl border border-border/70 bg-card/45 shadow-sm">
          <div className="flex flex-col items-center justify-between gap-3 px-4 py-4 text-center text-xs text-muted-foreground sm:flex-row sm:px-5 sm:text-start">
            <p>
              © {year} {c.hero.name} <span className="mx-1 text-border">·</span> {f.rights}
            </p>
            <p className="inline-flex items-center justify-center gap-1.5">
              {f.crafted}
              <span className="inline-block animate-pulse text-rose-500" aria-hidden="true">
                ♥
              </span>
            </p>
            <Button
              asChild
              variant="outline"
              size="sm"
              className="btn-glow h-8 rounded-full border-border/80 bg-background/60 px-3 text-xs"
            >
              <a href="#top" aria-label={f.backToTop}>
                <ArrowUp data-icon="inline-start" className="size-3.5" />
                {f.backToTop}
              </a>
            </Button>
          </div>
        </div>
      </div>
    </footer>
  );
}
