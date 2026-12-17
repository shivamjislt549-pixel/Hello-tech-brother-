# Windows RDP (Easy) — GitHub Actions + Tailscale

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
   - **Reusable** — ON kar sakte ho (taaki har run par naya key na banana pade)
   - **Ephemeral** — ON rakho (run khatam = device khud delete, saaf-suthra)
   - Expiry — jitni lambi mile utni set karo (key expire = RDP fail)
4. Key copy kar lo (ek hi baar dikhti hai)

### Step 2 — GitHub secret daalo
1. Is repo me jao → **Settings → Secrets and variables → Actions**
2. **New repository secret** dabao:
   - Name: `TAILSCALE_AUTH_KEY`
   - Value: Step 1 wali key paste karo
3. Save karo ✅

> ⚠️ **Repo ko Private kar do:** Settings → Danger Zone → Change visibility → Private.
> Kyunki run ka password Summary/Log me dikhta hai (sirf tumhe dikhe, sabko nahi).

### Step 3 — Apne devices par Tailscale lagao
Jis PC/phone se connect karna hai, usi Tailscale account se login karke ON karo:
- Windows/Mac: https://tailscale.com/download
- Android: Play Store se **Tailscale** app
- iPhone: App Store se **Tailscale** app

Yahi sabse important step hai — RDP sirf tumhare Tailscale network ke andar khulta hai,
internet par nahi. Isliye ye safe hai.

---

## RDP chalao

1. Repo me **Actions** tab kholo
2. Left side **Windows RDP (Easy)** select karo
3. **Run workflow** dabao → device ka naam default `win-rdp` rehne do → green button
4. 2–5 minute ruko. Jab step **6. RDP details dikhao** complete ho jaye:
   - **Summary page** (run ke upar wale hisse) par table milega:
     - Address: `100.x.x.x:3389`
     - Username: `RDP`
     - Password: har run par **naya** random password
5. Password copy kar lo, phir connect karo 👇

### Connect kaise karein?

**Windows PC (sabse easy):**
1. `Win + R` dabao → `mstsc` likho → Enter
2. Computer me address daalo, jaise `100.100.100.100:3389` → Connect
3. Username `RDP` aur diya hua password daalo

**Ek-click file banao (Windows):**
```powershell
python make-rdp-file.py --address 100.100.100.100:3389
# phir windows-rdp.rdp file par double-click karo
```

**Android:** RD Client app → Add PC → address, username, password daalo
**Mac:** Microsoft Remote Desktop app → Add PC → wahi details

> Session **max ~6 ghante** chalega (GitHub ka rule hai, isse zyada kisi
> free runner par nahi milta). Time khatam? Actions se workflow dobara Run karo —
> naya IP + naya password milega.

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
| Device naam fixed/awkward | Run se pehle naam badal sakte ho (default `win-rdp`) |
| 2 run ek saath chal jate the | Ek time par ek hi session (`concurrency`) |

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
