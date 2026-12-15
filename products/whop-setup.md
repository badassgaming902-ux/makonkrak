# Makonkrak on Whop: setup sheet

Business: **Makonkrak** `biz_mdny4dh2KOaxq5` (whop.com/makonkrak)

## Live lineup (fresh start, 2026-12-15)

| Item | IDs | Checkout |
|---|---|---|
| The First Crack (free, 7 days) | `prod_PiqW2gfaJQE8q` / `plan_YqHVWW9FvFrfk` | https://whop.com/checkout/ch_UCMbUsOPDWoedfS/ |
| The Crack Protocol ($19, one-time) + The Krak Prompts | `prod_5QLae4o9lGs0s` / `plan_ImJawUusubiGR` | https://whop.com/checkout/ch_LgFXDShRzkuaRmg/ |
| Files section "The First Crack PDF" | `exp_afcpMcnpWrFZhJ` | |
| Files section "The Crack Protocol PDFs" | `exp_S2vwys9Ql89S6l` | |
| Gallery banners (1920x1080) | `whop/v2-banner-first-crack.png`, `whop/v2-banner-crack-protocol.png` (uploaded) | |
| Business logo + description | `whop/v2-logo.png` (uploaded via `PATCH /api/v1/companies/{biz}`) | |
| Business banner (3000x1000) | `whop/v2-banner-business.png` (upload by hand if it doesn't show) | |
| Site build (LIVE 2026-12-15) | `apbu_narfRUB6RpsaB` | https://makonkrak.whop.site |

PDFs: `products/v2/`. Rebuild: `cd products/build && python3 first_crack.py && python3 protocol.py && python3 prompts_dark.py && node render2.js`.

### To do in the dashboard
1. The First Crack → Files "The First Crack PDF": upload `v2/The-First-Crack-FREE.pdf`.
2. The Crack Protocol → Files "The Crack Protocol PDFs": upload `v2/The-Crack-Protocol.pdf` and `v2/The-Krak-Prompts-BONUS.pdf`.
3. Test both with a second email.

### Retired (hidden, not deleted; existing buyers keep access)
Krak Starter `prod_pEHnjXfsrT0dR`, The Krak System `prod_S6VyIi3ahcckQ`. UNHIRED `prod_9VqzIV654adAS` untouched.

---

# Archive: the first lineup (2026-12-08)

## What's set up

| Item | IDs | Checkout |
|---|---|---|
| Krak Starter (free), 5 prompts | `prod_pEHnjXfsrT0dR` / `plan_JRTRb9CFztnZt` | https://whop.com/checkout/ch_Iwtdv9age53KpSb/ |
| The Krak System ($12, one-time) + bonus prompt pack | `prod_S6VyIi3ahcckQ` / `plan_5UFWNTgFcqayS` | https://whop.com/checkout/ch_1UaxQ83kfSdngN1/ |
| Files section "Krak Starter PDF" (Starter only) | `exp_OaIDtylofIPcX8` | |
| Files section "The Krak System PDFs" (Krak System only) | `exp_grG8n8HpPsEuVY` | |
| Business banner (3000x1000) | `whop/banner-business.png` | |
| Product gallery banners (1920x1080) | `whop/banner-krak-system.png`, `whop/banner-krak-starter.png` | |
| Website app | `app_PnSIcVqOd1TvPB` → makonkrak.whop.site | |
| Site build (LIVE since 2026-12-08) | `apbu_dY2e8wMxmRAk1` | https://makonkrak.whop.site |

Untouched: THE UNHIRED COMPANY (`prod_9VqzIV654adAS`) and its Chat, Forums, Content and Files sections. It is not shown on the new site.

## To do in the dashboard (the API cannot upload into a Files section)

1. **Krak Starter → Files section "Krak Starter PDF"**: upload `Krak-Starter-FREE.pdf`.
2. **The Krak System → Files section "The Krak System PDFs"**: upload `The-Krak-System.pdf` and `The-Krak-Prompt-Pack-BONUS.pdf`.
3. Test both with a second email: claim the free one, buy the $12 one, and check the files show up.
4. Done: the site is live.

## Notes

- The CLI must run with its own placeholder key, `WHOP_API_KEY=apik_makonkrakproxy_placeholder`. The old placeholder is cached to Halfdone in `~/.config/whop/api-key-accounts.json`.
- The business description leads with The Krak System (rewritten 2026-12-08). UNHIRED is still sold but sits below it on the store page.
- Rebuild the PDFs: `cd products/build && python3 guide.py && python3 pack.py bonus && python3 starter.py && node render.js` (pass `REMEASURE=1` to pack.py after editing prompt text).
