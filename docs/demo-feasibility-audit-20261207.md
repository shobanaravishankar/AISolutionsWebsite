# Five industry demos: implementation and claims audit

Reviewed December 7, 2026. **Production remains on hold for current-source reconciliation and deployment access.** This review covers every narration/dialogue line and on-screen state in the five 300-second first cuts, with the revision-2 corrections recorded below. Table times refer to the original cuts; the revised scene timeline is included with the release evidence. The media manifest identifies the exact files and hashes.

Revision 2 uses the user's selected casting: Jenny for the AI assistant, Neerja Expressive for customers/callers/owners, and Aria for narration and professional reviewer roles. All five films were rebuilt as animated workflow illustrations, with the financial wording corrections incorporated. The animation is authored scenario data, not evidence of a working integration. The source handoff from **Krish's Codex** is still pending; the recovered public-homepage checkpoint does not establish complete source synchronization.

## Finding

All five describe bounded workflows that can be engineered with appropriate business systems. **None is verified here as a complete, deployed customer workflow.** The films are scripted illustrations, not system recordings. Existing evidence supports a spa voice/demo-calendar prototype and a limited coordinator SMS delivery test; that does not establish restaurant ordering, real salon arrivals, legal/financial portals, or marketing publishing.

Classification used below:

- **Existing evidence:** implementation or recorded test evidence was inspected. Its limited scope is stated; this audit did not repeat production actions.
- **Build/integration required:** a practical implementation path exists, but the required end-to-end business connection is not evidenced in this project.
- **Unsupported as a general promise:** a claim would be misleading without the stated narrower condition. These are concrete content restrictions, not fixed by an “illustrative” label alone.

The rejected first cuts used Windows System.Speech: Microsoft Mark narrator, Microsoft Zira Desktop assistant, Microsoft David Desktop other speakers, rate -1. They remain preserved under their original filenames. The revised media use the selected neural voices and separate versioned filenames; the originals are not final-release assets.

## Restaurant — Harbor Kitchen

| Time | Claim or action | Assessment and required implementation |
|---|---|---|
| 0:20–1:11 | Answer menu, ingredient, price and preparation-time questions | Build/integration required. Use a versioned, restaurant-approved menu and live sold-out/accepting-orders feed. Recipe ingredients cannot establish cross-contact safety. Staff must handle allergy suitability, as the later scene already states. |
| 1:11–1:51 | Retain modifications, read back quantities/price/pickup, obtain order-contact consent | Feasible with structured order state and explicit confirmation. Tax, modifiers and availability need deterministic validation, not language-model arithmetic. Record consent purpose separately from marketing. |
| 1:51–2:10 | Submit to kitchen; report acceptance and preparation started; use restaurant checkout link | Build/integration required. Save an order ID, reconcile retries, and wait for a genuine kitchen acknowledgement. A successful API create response alone does not prove a person/kitchen accepted the order. A selected POS may require payment before showing the order in its operational UI. Verify this on the selected POS/KDS; the generic film is not a compatibility claim. [Square order flow](https://developer.squareup.com/docs/orders-api/how-it-works). |
| 2:10–2:32 | Kitchen accepts a late modification | Build/integration required. Check the current preparation state; obtain an actual accepted update or staff response. Preserve the original order on refusal. Never infer acceptance from a submitted change. |
| 2:32–3:44 | Ready/uncollected status, pickup text, one follow-up call after no response | Build/integration required. Kitchen/staff must supply ready and collected events. Add a durable scheduler, inbound-message handler, opt-out handling, idempotency and a final status check before contact. An SMS delivery receipt does not mean the customer read it. [Twilio message webhooks](https://www.twilio.com/docs/usage/webhooks/messaging-webhooks). |
| 3:44–3:59 | Record ETA, notify staff, stop further reminders | Build/integration required. Persist the reply against the correct order; cancel queued contact and reconcile races with staff takeover/collection. One successful coordinator SMS test does not verify this workflow. |
| 3:59–4:39 | Allergy escalation, hours/location/status, connected delivery, exceptions | Feasible within maintained facts and a staffed escalation path. Delivery needs a separate authorized dispatch integration. Do not promise universal delivery/POS support; Square's delivery fulfillment access has specific restrictions. [Square fulfillment documentation](https://developer.squareup.com/docs/orders-api/fulfillments). |
| 4:39–5:00 | Scoped trial and outcome measurement | Feasible as an invitation to scope a trial, not a promise to build arbitrary integrations in one or two weeks or guarantee savings. Establish baseline errors, staff interruptions, pickup outcomes and correction effort. |

**Unsupported expansion to avoid:** “Works with any restaurant system,” “kitchen accepted” based only on request submission, or “customer received/read” based only on send success.

## Salon and spa — Willow Spa

| Time | Claim or action | Assessment and required implementation |
|---|---|---|
| 0:20–1:25 | Match a relaxation preference to approved services and prices | Existing evidence for service lookup and a voice conversation in the spa prototype; exact Willow script is fictional. Configure each business's descriptions, current prices and escalation rules. Service guidance must not become a medical suitability decision. |
| 1:25–2:12 | Read availability, save booking, confirm only after receipt | Existing evidence for a simulated-calendar lifecycle: booking, moving and cancelling with transactional conflict checks and repeat-request handling. **No real Booksy/salon-calendar integration is established by that code.** A real calendar needs selected-provider access and reconciliation. Square is one feasible option; seller-level writes have subscription/permission requirements. [Square Bookings](https://developer.squareup.com/docs/bookings-api/what-it-is). |
| 2:12–2:58 | Send confirmation/instructions and pre-visit reminder; suppress cancelled/rescheduled/opted-out contact | Build/integration required for this complete workflow. Need real contact data, provider delivery states, timezone-aware scheduling and cancellation of stale jobs. Calendar webhooks can supply booking changes within the granted scope; they do not implement the reminder worker. [Square booking webhooks](https://developer.squareup.com/docs/bookings-api/use-webhooks). |
| 2:58–3:29 | At five minutes late, check actual front-desk arrival status before texting | **Critical dependency.** The inspected prototype has confirmed/cancelled/completed/no-show states; no demonstrated live arrival feed. Add staff check-in or a trusted arrival integration. Appointment time passing is not proof of absence. If status is unknown or stale, route to staff and suppress automatic late contact. |
| 3:29–4:08 | No reply/no check-in triggers one call; reply stops follow-ups | Build/integration required. Recheck both channels immediately before dialing; handle busy/no-answer/voicemail and opt-outs. A conversational outbound voice API exists, but that alone does not establish this scheduler or its stop conditions. [Retell Create Phone Call](https://docs.retellai.com/api-references/create-phone-call). |
| 4:08–5:00 | Reception gets ETA; staff controls schedule; agreed trial | Feasible with a staff inbox/acknowledgement and a scoped trial. The video correctly avoids guaranteeing extended treatment. Measure actual interruptions, missed visits and corrections; do not invent savings. |

**Unsupported expansion to avoid:** presenting the current prototype as connected to a real salon calendar or asserting that it observes physical arrival automatically.

## Legal services — Oakbridge

| Time | Claim or action | Assessment and required implementation |
|---|---|---|
| 0:21–1:08 | Verify identity and show only the authorized matter | Build/integration required. Firm-approved authentication, client-to-matter authorization checked on every request, audited staff roles and session expiry. Caller ID or knowing a name/phone number is insufficient. No such legal portal was verified in this project. |
| 1:08–1:51 | Explain received/missing items and provide secure upload | Build/integration required. Matter-specific checklist, reliable receipt store, authorization on upload/download, file-type/size validation, malware handling and retention policy. A public upload URL alone does not satisfy the security claim. |
| 1:51–2:25 | Extract text/dates/parties, link facts to source pages, flag uncertain date | Technically feasible OCR plus a source-linked extraction/review pipeline. OCR provides text, page location and confidence; it does not guarantee fact correctness or legal deadlines. Preserve the source and require review of uncertainty. [Microsoft Document Intelligence Read](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept-read?view=doc-intel-4.0.0). |
| 2:25–2:48 | Route legal judgment and scheduling to the lawyer | Feasible with a real staff queue and approved scheduling connection. Do not mark a question handled merely because an item was queued. The script correctly withholds a legal conclusion. |
| 2:48–3:40 | Chronology, missing-item list, editable acknowledgement from template | Feasible drafting and document generation; new matter/workspace integration required. Dates and statements must remain tied to sources. Use the firm's versioned template; drafts remain unsent until a reviewer approves the exact version. |
| 3:40–4:00 | Review approval, delivery receipt, visible failure | Build/integration required. Bind approval to the artifact and recipient; distinguish queued/sent/delivered/failed. A send API acceptance is not proof the client read it. |
| 4:00–5:00 | Separate new-client intake, firm acceptance, scoped measurement | Feasible with a separate intake flow and firm review/conflict process. No automatic representation, legal opinion or promised deadline calculation. Track corrections as well as preparation time. |

**Unsupported expansion to avoid:** “secure legal assistant already deployed,” automatic legal judgments, or perfect OCR. The video does not demonstrate these, and they must not be implied in sales copy.

## Financial services — Northline

| Time | Claim or action | Assessment and required implementation |
|---|---|---|
| 0:22–1:12 | Verified secure portal and service-specific checklist | Build/integration required. An authenticated, authorized client workspace, purpose-limited data collection, audit trail and firm-approved checklist. No financial onboarding integration was found in the inspected evidence. |
| 1:12–1:59 | Guide upload and signature while client controls signing | Feasible with a document repository and e-sign provider. Agent guides; client signs. Expose real document states without collecting sensitive material in an ordinary public chat. |
| 1:59–2:19 | File readability, listed pages and requested statement period | Feasible structural checks plus OCR and review. PDF page count only counts uploaded pages; it cannot prove the original document is complete. |
| 2:19–2:35 | Original: “Page two missing” on screen | **Corrected in revision 2 (2:18–2:34).** On screen: “Printed labels: pages 1 and 3 / Possible missing page 2 / Client confirmation requested.” Speech now asks the client to check the apparent missing printed page. Requires readable original page labels or an independently known expected page inventory. Otherwise report that completeness could not be verified. |
| 2:48–3:05 | Original: “Statement complete”; required pages now present | **Corrected in revision 2 (2:47–3:06).** On screen: “Expected page labels present / Agreement awaiting signature / Adviser review remains.” Speech explicitly says the adviser must still review the document. Never claim semantic completeness from OCR/page count alone. [OCR page/confidence output](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept-read?view=doc-intel-4.0.0). |
| 3:05–3:31 | Refer investment choice to adviser | Feasible routing; the script correctly does not select an investment or approve eligibility. Preserve this boundary in implementation. |
| 3:31–4:28 | Reminder suppressed after signature; package ready for review | Build/integration required. Verify e-sign completion with provider state/events, reconcile duplicate/out-of-order events, recheck before contact and retain withdrawal/opt-out states. Docusign distinguishes sent, viewed and completed; a viewed envelope is not a signed agreement. [Docusign status codes](https://developers.docusign.com/docs/esign-rest-api/esign101/concepts/envelopes/status-codes), [webhooks](https://developers.docusign.com/platform/webhooks). |
| 4:28–5:00 | Adviser handoff and trial measurement | Feasible with confirmed staff notification and linked source documents. “Ready for review” does not imply account, compliance or investment approval. |

**Unsupported expansion to avoid:** arbitrary-document completeness guarantees, account approval, or fully secure onboarding inferred from a mock screen. The financial handoff graphic now ends at “Ready for adviser”; it does not depict account approval.

## Marketing

| Time | Claim or action | Assessment and required implementation |
|---|---|---|
| 0:21–1:44 | Draft caption, email and schedule from approved service/offer/photo/link | Feasible authoring. Business must supply permitted assets and current facts; use a review step to catch unsupported prices, reviews, availability and promises. Generic content creation is not evidence of an implemented marketing operations platform. |
| 1:44–2:13 | Revise, preview on mobile, obtain final approval | Feasible preview and approval store. Bind approval to exact text, assets, audience, timezone and scheduled time. A later edit invalidates approval. |
| 2:13–2:46 | Publish social post and schedule email; display failures | Build/integration required. Choose actual channels and validate account eligibility, access tokens, media rules and publication states. Instagram API publishing requires professional accounts and appropriate publishing permissions; business/app access approval may be necessary. [Meta publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing/). Email scheduling is available through services such as Mailchimp; queue acceptance is distinct from final delivery. [Mailchimp schedule endpoint](https://mailchimp.com/developer/marketing/api/campaigns/schedule-campaign/). |
| 2:46–3:31 | Respond to inquiries with approved facts and route booking | Build/integration required. Each inbox has its own permissions and channel rules. Link to live booking availability rather than inventing it. Preserve campaign source only where actually observed; escalate complaints and uncertain answers. |
| 3:31–4:03 | Adapt campaign to restaurant/legal/finance | Feasible with business-specific facts and reviewer approval. One generic publishing integration does not remove professional review requirements for those businesses. |
| 4:03–4:43 | Separate views, inquiries, attributable outcomes and contribution | Feasible analytics only with defined event sources, deduplication and reliable campaign-to-customer linking. Unknown attribution remains unknown. Views are not sales; distinguish gross revenue, contribution and time saved. No outcome figures in the film are established business results. |
| 4:43–5:00 | One scoped campaign trial | Feasible after channels, access, review and measurement are agreed. Do not promise audience growth, customers, financial return or arbitrary platform support. |

## Evidence boundaries and release conditions

Local evidence inspected: the campaign scripts/timeline/rendering pipeline; `aria-serenity-glamour` README and booking lifecycle/Netlify implementation at local revision `9347e2b`; the later project callback status record reporting one delivered coordinator test SMS. No private contact data or credentials are included in this report. Historical planning documents are not treated as current deployment proof.

Before representing any workflow as working for a client, test it with that client's selected systems: authorized access, actual success/failure receipts, retries without duplicates, concurrent changes, expired connections, staff takeover, consent withdrawal and stop conditions. These are implementation acceptance requirements; this content audit did not execute real customer actions.

Before production replacement: reconcile Krish's Codex's current source and deployment mapping, apply the bounded homepage update there, and validate it on the real origin. Current GitHub `dist/` is an older website and must not replace production. The media revision does not remove any business-integration requirement in this audit.
