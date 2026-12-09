# ASES client logo review and publication status

Research checked on 9 December 2026. The seven portfolio names are supplied by ASES. A confirmed public company listing identifies the company. The ASES relationship, preferred public spelling and permission to display its artwork still require management review.

| ASES-supplied name | Identity and artwork evidence | Local review asset | Publication permission |
| --- | --- | --- | --- |
| Pak Star Automobile Pvt Ltd | No exact company identity or original mark established from the accessible sources. | Company name | Unconfirmed |
| Al Badar Engineering Company Pvt Ltd | The PAAPAM member and exhibitor directories identify Al Badar Engineering Company (Pvt) Ltd. and link the company domain. That domain serves its own mark. [Member directory](https://paapam.com/members-a-e) · [Exhibitor directory](https://paapam.com/exhibitors-directory) · [Official site](https://www.albadarengg.com/) · [Original logo](https://www.albadarengg.com/assets/images/logo.png) | `src/client-logos/pending/al-badar.webp` · 640 × 403, from a 1874 × 1180 transparent PNG | Pending written permission and management approval |
| Senior Automobile Pvt Ltd | No exact company identity or original mark established from the accessible sources. | Company name | Unconfirmed |
| Hi Power Automobile Pvt Ltd | No exact company identity or original mark established from the accessible sources. | Company name | Unconfirmed |
| TBM Automobile Pvt Ltd | No exact company identity or original mark established from the accessible sources. | Company name | Unconfirmed |
| United Auto Industry Pvt Ltd | The Pakistan Automotive Manufacturers Association profile and the United Motorcycle site identify United Auto **Industries** (Pvt.) Ltd. ASES should confirm its supplied singular spelling refers to this entity before approval. The official site uses the transparent United Motorcycle mark. [PAMA profile](https://pama.org.pk/2021/11/15/united-auto-industries-pvt-ltd/) · [Official company profile](https://unitedmotorcycle.com.pk/about-us/) · [Original logo](https://unitedmotorcycle.com.pk/media/2025/05/united-logo.png) | `src/client-logos/pending/united-auto.png` · original 167 × 78 PNG | Pending identity confirmation by ASES, written permission and management approval |
| Automotive Engineering Pvt Ltd | The specific name appears in the PAAPAM A–E member directory. No authenticated logo was located for that entry. [Member directory](https://paapam.com/members-a-e) | Company name | Unconfirmed |

The United website media listings contain two copies at the same native size. The larger 500 × 325 association JPG uses a different wordmark lockup with an opaque background. The review therefore uses the current transparent official PNG at or below native size. The Al Badar master stays local. Its review WebP preserves the reported aspect ratio, transparency and artwork using a smaller canvas and lossless encoding. Neither source needed background removal.

The PAMA members and PAAPAM alphabetical and exhibitor directories were checked. The public search engines returned traffic challenges or unrelated results on several of the remaining names. The engineering exporters PDF did not complete downloading. These limitations leave the five matching logos unresolved, including the directory-confirmed Automotive Engineering name. An official company URL or an owner-supplied brand file with documented permission would resolve each missing candidate.

## Review and release

- Run `python src/build.py --review-client-logos` to build `dist-client-review/`. Serve this directory only through an authenticated review preview. Candidate artwork under `src/client-logos/pending/` and private build output are excluded from public Git and deployment. Keep the originals with the local review files.
- The regular `python src/build.py` output is `dist/`. It uses all seven name fallbacks until corresponding artwork is explicitly approved. Deploy only this directory to public Pages previews or production.
- To approve a logo, confirm the customer entity, its public name and written permission. Keep private source documents separately and record a non-sensitive permission reference. Place the permission-cleared file in `src/client-logos/approved/`, set `identity_verified` and `approved_for_publication` to true, and set `permission.status` to `approved` with `permission.reference`. Keep the official source URL, dimensions and format in `src/clients.json`.

## Approval update — 9 December 2026
ASES confirmed publication permission for Al Badar and United in conversation. This is management's attestation, not independently obtained client permission documentation. Both source files were retrieved again, checked for transparent pixels and dimensions, and committed under approved/. Five remaining companies retain name fallbacks. United uses the verified public company spelling in the published configuration.
