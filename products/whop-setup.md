# Makonkrak on Whop: setup sheet

Business: **Makonkrak** `biz_mdny4dh2KOaxq5` (whop.com/makonkrak)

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
- The business description on Whop still describes The Unhired Company. Change it in Settings if Makonkrak should lead with The Krak System.
- Rebuild the PDFs: `cd products/build && python3 guide.py && python3 pack.py bonus && python3 starter.py && node render.js` (pass `REMEASURE=1` to pack.py after editing prompt text).
