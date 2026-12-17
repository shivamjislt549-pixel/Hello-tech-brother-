# Ajooba — Windows RDP (GitHub Actions + Tailscale)

GitHub ke free Windows machine par **6 ghante wala Windows RDP** chalao,
bina kisi server ke. Sirf 2 cheez chahiye: GitHub account + Tailscale account.

> Ye original `Hello-tech-brother-` repo ke `main.yml` ka easy version hai.
> Saara purana kaam wahi hai — bas setup, messages aur galtiyan easy kar di hain.

---

## 5 minute me setup (sirf ek baar)

### Step 1 — Tailscale auth key banao
1. https://tailscale.com par free account banao / login karo
2. **Settings → Keys → Generate auth key**
3. Banate time:
   - **Reusable** — **ON lazmi hai** ⭐ (OFF rakha to key sirf EK run chalegi, dusre run par auto-connect fail hoga aur har baar naya key banana padega)
   - **Ephemeral** — ON rakho (run khatam = device khud delete, saaf-suthra)
   - Expiry — jitni lambi mile utni set karo (key expire = RDP fail)
5. (Ek baar) Agar Tailscale admin me **device approval ON** hai to use OFF kar do:
   Admin console → Settings → Device management → "Require approval for new devices" OFF.
   Isse har run ka device khud auto-approve hoga, manual click nahi padega.
   (Approval ON rakhna hai to Step 2 wala optional API token do — workflow khud approve karega.)
4. Key copy kar lo (ek hi baar dikhti hai)

### Step 2 — GitHub secret daalo
1. Is repo me jao → **Settings → Secrets and variables → Actions**
2. **New repository secret** dabao:
   - Name: `TAILSCALE_AUTH_KEY`
   - Value: Step 1 wali key paste karo
3. Save karo ✅

**Optional (sirf agar device approval ON rakha hai):** ek dusra secret
`TAILSCALE_API_TOKEN` bhi daal sakte ho — Tailscale Admin → Settings → Keys →
"Generate access token" (OAuth client me `devices:write` scope ke saath).
Workflow phir har run par device **khud auto-approve** kar dega, manual click zero.
Na daalo to bhi chalega — upar Step 1 wala approval-OFF tareeka kaafi hai.

> ⚠️ **Repo ko Private kar do:** Settings → Danger Zone → Change visibility → Private.
> Kyunki run ka password Summary/Log me dikhta hai (sirf tumhe dikhe, sabko nahi).

### Step 3 — Apne devices par Tailscale lagao
Jis PC/phone se connect karna hai, usi Tailscale account se login karke ON karo:
- Windows/Mac: https://tailscale.com/download
- Android: Play Store se **Tailscale** app
- iPhone: App Store se **Tailscale** app

Yahi sabse important step hai — RDP sirf tumhare Tailscale network ke andar khulta hai,
internet par nahi. Isliye ye safe hai.

### Step 3B — Auto-connect ON karo (ek baar, phir roz manually kuch nahi) ⭐
Workflow side Tailscale **khud auto-connect** hota hai (auth key se), aur disconnect
ho to khud wapas jud jata hai. Tumhare device par bhi ek baar ye setting kar lo,
phir roz manually connect karne ki zaroorat nahi:

- **Windows PC:** Tailscale install hone par uski service **Automatic** rehti hai —
  PC restart ho tab bhi khud chal padti hai. Bas ek baar app se login kar lo.
  (Check: `services.msc` → Tailscale → Startup type: Automatic. App setting me
  "Start on login" bhi ON kar do.)
- **Android:** Tailscale app me toggle ON karo, phir phone Settings →
  Network & internet → VPN → Tailscale ⚙️ → **Always-on VPN: ON**.
  Battery settings me Tailscale ko **Unrestricted** karo taaki system use band na kare.
- **iPhone/iPad:** Tailscale app ON karo → iOS Settings → General → VPN →
  Tailscale (i) → **Connect On Demand: ON**.
- **Mac:** Tailscale app ko Login Items me add karo (open at login) — ek baar login ke baad khud judta rahega.

Iske baad roz bas `.rdp` file double-click karna hai — **manually IP/URL daalne ki zaroorat nahi** (neeche dekho).

---

## RDP chalao

1. Repo me **Actions** tab kholo
2. Left side **Ajooba** select karo
3. **Run workflow** dabao → device ka naam default `ajooba` rehne do → green button
4. 2–5 minute ruko. Jab step **6. RDP details dikhao** complete ho jaye:
   - **Summary page** (run ke upar wale hisse) par table milega:
     - Address (naam wala): `ajooba.tailxxxx.ts.net:3389` ← **yahi use karo, har run par same naam**
     - IP (backup): `100.x.x.x:3389`
     - Username: `RDP`
     - Password: har run par **naya** random password
5. Password copy kar lo, phir connect karo 👇

### Connect kaise karein? (roz manually IP nahi daalna padega)

**Ek-click file banao (Windows) — bas ek baar:**
```powershell
python make-rdp-file.py --address ajooba.tailxxxx.ts.net:3389
# phir windows-rdp.rdp file par double-click karo - roz yahi file chalegi
```

**Windows PC (bina file ke):**
1. `Win + R` dabao → `mstsc` likho → Enter
2. Computer me naam wali address daalo, jaise `ajooba.tailxxxx.ts.net:3389` → Connect
3. Username `RDP` aur diya hua password daalo

**Android:** RD Client app → Add PC → address, username, password daalo
**Mac:** Microsoft Remote Desktop app → Add PC → wahi details

> Session **max ~6 ghante** chalega (GitHub ka rule hai, isse zyada kisi
> free runner par nahi milta). Time khatam? Actions se workflow dobara Run karo —
> naam same rahega (`ajooba...`), sirf naya password milega. Purani `.rdp` file chalti rahegi!

---

## Kya-kya fix kiya original se? (Easy version me naya kya hai)

| Original problem | Easy version |
|---|---|
| `timeout-minutes: 3600` (GitHub max 360 hai) | `360` kar diya ✅ |
| Har push par auto RDP start (minutes waste) | Sirf **Run workflow** button se start hota hai |
| Password sirf logs me chhupa milta tha | **Summary page** par saaf table me dikhta hai |
| Secret na ho to ajeeb error aata tha | Turant saaf Hindi message: "secret missing hai, yahan daalo" |
| Auth key command me khul kar dikhti thi | Ab `env:` sekhret me hai, logs me mask |
| Tailscale purana version (1.82.0) hardcode | Latest stable khud aata hai |
| IP na mile to fail, pata nahi kyun | 30 baar try + saaf error message |
| Infinite loop, kab band hoga pata nahi | ~5.5 ghante ke baad khud graceful band, baaki time log me dikhta rehta hai |
| Device naam fixed/awkward | Run se pehle naam badal sakte ho (default `ajooba`) |
| 2 run ek saath chal jate the | Ek time par ek hi session (`concurrency`) |
| Tailscale manually connect karna padta tha | **Auto-connect ON** — service Automatic + auto-reconnect (disconnect ho to khud jud jata hai) |
| Roz IP/URL manually daalna padta tha | **MagicDNS naam** (`ajooba.tailxxxx.ts.net`) — ek baar `.rdp` file banao, roz double-click |

Original workflow bilkul delete nahi hui — same file hai
(`.github/workflows/main.yml`), same secret naam hai `TAILSCALE_AUTH_KEY`,
same user hai `RDP`. Sirf easy aur sahi bana diya hai.

---

## Troubleshooting

| Problem | Hal |
|---|---|
| "TAILSCALE_AUTH_KEY secret missing" error | Step 2 dobara karo — naam bilkul `TAILSCALE_AUTH_KEY` hona chahiye |
| "Tailscale connect fail" | Auth key expire/galat hai. Tailscale → Settings → Keys → naya key (Ephemeral ON) banao, secret update karo |
| RDP connect nahi ho raha | Apne PC/phone par Tailscale **ON** hai? Usi account se login ho? Address me `:3389` hai? |
| Naam (`ajooba...ts.net`) se connect nahi ho raha | Device par Tailscale ka MagicDNS ON karo (app settings), ya backup IP `100.x.x.x:3389` use karo. Step 3B wali auto-connect setting bhi check karo |
| Tailscale khud jud nahi raha (phone par) | Android: Always-on VPN ON + Battery Unrestricted. iPhone: Connect On Demand ON. Windows: service Automatic + "Start on login" ON |
| "Tailscale IP nahi mila" | Workflow dobara Run karo (kabhi-kabhi network slow hota hai) |
| Password galat bol raha hai | Har run ka password naya hota hai. Ussi run ke Summary page wala password use karo |
| 6 ghante baad band ho gaya | Normal hai. Dobara Run workflow karo |
| Device Tailscale list me bharte ja rahe hain | Auth key banate time **Ephemeral ON** karo, purane device delete kar do |

---

## Safety rules (zaroor padho)

1. **Repo Private rakho** — password run ke Summary me dikhta hai.
2. **Auth key kabhi share mat karo** — ye tumhare network ki chaabi hai.
3. GitHub token / Tailscale key ko code me **kabhi mat likho** — sirf Secrets me.
4. Agar token/key kabhi chat ya kahin paste ho jaye to **turant naya bana lo, purana delete kar do**.
5. Is RDP par sirf apna/permission wala kaam karo.

## Files

| File | Kaam |
|---|---|
| `.github/workflows/main.yml` | Asli RDP workflow (bas yahi chalaana hai) |
| `make-rdp-file.py` | Double-click wali `.rdp` file banata hai |
| `README.md` | Yehi guide |
