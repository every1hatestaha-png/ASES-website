# Source recovery

The earlier `ASES-image-review.zip` was an editable static Python candidate. Its production CSS and branding differed, and it used remote image URLs and older metadata. The archive's production JavaScript matched the live asset by SHA-256.

The recovery captured and compared six public pages, the custom 404, the sitemap, robots, both production stylesheets, the JavaScript, the transparent logo and all nine served stock images. The baseline build matched those response bodies byte for byte. The additional `_headers` file expresses the observed production response policy. Account-wide rules and any source files never served publicly could not be reconstructed from responses.

The Git baseline is `30ce155da2b56b55ccea978bd01840e8e90495b9` on `main`. The implementation and tests are on `ases-recovery-preview`. Keep the live Pages production deployment `1f18b060-2ca3-4a57-8a38-6f9223fb7ff6` available for rollback.

## Source of truth

1. Edit the templates, checked data or public assets in Git.
2. Run the static build, syntax checks and browser suite documented in the README.
3. Upload the generated `dist/` to a separate branch on the existing Cloudflare Pages project.
4. Verify routes, assets, headers, mobile behavior, search metadata and the RFQ handoff against the branch deployment before promoting a release.

Client logo files, private RFQ submission, private drawing storage, verified catalogue records, authentic facility photography, webmaster dashboards and account-level alias and analytics changes require the approvals or material listed in the accompanying reports.
