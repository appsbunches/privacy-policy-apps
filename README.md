# Privacy policies

Privacy policy pages for our apps, served with GitHub Pages. Each app has its own folder.

<!-- apps:start -->
| App | Privacy policy |
|---|---|
| Dragon jig \| دراقون جيق | https://appsbunches.github.io/privacy-policy-apps/dragon-jig/ |
<!-- apps:end -->

## Add an app

1. Add an entry to `apps.json`:

   ```json
   {
     "slug": "my-app",
     "name": "My App | تطبيقي",
     "country": "Saudi Arabia",
     "updated": "2026-01-31",
     "email": "support@example.com",
     "phone": "+966500000000",
     "website": "https://example.com/"
   }
   ```

   `slug` is the end of the link. `country`, `phone` and `website` are optional;
   `country` defaults to Saudi Arabia.
2. Run `python3 build.py`. It writes every app's page and the table above.
3. Commit and push. The page is live within a minute or so.

Check that the policy matches what the app really collects before publishing it.

## Change the wording

Edit `template/privacy-policy.html`, update the `updated` date of the affected apps, and run
`python3 build.py`. Do not edit an app's `index.html` by hand: the next build overwrites it.
