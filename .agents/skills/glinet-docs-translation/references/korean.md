# Korean Translation Rules {#korean-translation-rules}

## Style and Terminology {#style-and-terminology}

- Write natural, concise Korean for official technical support documentation. Use formal explanatory endings (`합니다`, `됩니다`) and consistent instructions (`선택하세요`, `클릭하세요`, `연결하세요`). Avoid literal English word order and unnecessary `당신`.
- Use Korean spacing and half-width ASCII parentheses and punctuation. Do not apply Japanese full-width punctuation rules. Preserve literal UI values and technical data.
- Keep product names, models, brands and protocols unchanged: GL.iNet, GLKVM, KVM, Comet, Comet Pro, Comet PoE, Comet 5G, Comet Q, Comet X, Tailscale, ZeroTier, NetBird, HDMI, USB-C, BIOS, EDID, LAN, WAN, STUN.
- controlling device: `제어 장치`; controlled device: `제어 대상 장치`; target device: `대상 장치`; KVM device: `KVM 장치`. Never collapse these roles into one term.
- local access: `로컬 액세스`; remote access: `원격 액세스`; cloud service: `클라우드 서비스`; bind/unbind a device: `장치 연결` / `장치 연결 해제` (account association, not disconnecting cables).
- absolute/relative mouse mode: `절대/상대 마우스 모드`; virtual media: `가상 미디어`; serial console: `시리얼 콘솔`; firmware upgrade: `펌웨어 업그레이드`; factory reset: `공장 초기화`; unbrick: `작동 불능 상태 복구`.
- Use `화면`, `해상도`, `재생률`, `전원 공급`, `호스트 이름`, `장치 식별 정보` consistently. Keep Screen Wall as the feature name, optionally explain as `여러 장치의 화면을 한 번에 표시하는 기능` only where supported by the source.

## UI, Structure and Legal Scope {#ui-structure-and-legal-scope}

- Preserve actual English product UI labels and navigation, for example `**Settings** -> **Video**`, `**Absolute Mode**`, `**Bind To Cloud**`. Translate surrounding instructions, not labels shown in screenshots.
- Translate documentation navigation, page titles, feedback and other site-owned visible text into Korean. Keep code, file paths, commands, option values, links, image URLs, model names, versions, IP addresses and ports unchanged.
- Translate headings but reuse the exact current English explicit IDs. Preserve relative page paths, Markdown structure, admonition types, code blocks, table rows and technical values.
- Use `참고`, `팁`, `경고` for translated explicit admonition titles; keep the directive type such as `!!! Note` unchanged.
- Omit English-only `regulatory_statement.md` and legacy `fcc_ic_compliance_statements.md` pages, redirects, navigation and index entries. Do not copy German-only approved legal sections into Korean.

## Accuracy and Review {#accuracy-and-review}

- Read the full English source before translating. Translate all prose; no English placeholder paragraphs or mixed Japanese/Chinese fragments.
- Preserve distinctions between local browser access, cloud service, GLKVM app, Tailscale, ZeroTier and NetBird. Check device roles, account permissions, default states, negation, model-specific limits and warnings.
- Never invent compatibility claims, firmware behavior, hardware capabilities or troubleshooting advice. Report source ambiguities without speculative correction.
- Run structure and heading checks and a strict Korean build. Verify Korean search terms and mobile wrapping separately; a successful build alone does not prove search quality.
