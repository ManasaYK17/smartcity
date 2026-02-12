# Smart City Application Implementation Plan

## Backend Updates
- [x] Update models: Add fields like jurisdiction for police, timeline deadlines, notifications.
- [ ] Create APIs: Public complaints feed, create complaint with media/location, authority assign/update/upload, violence detection/submit, police alerts.
- [ ] Implement AI routing (mock: assign based on location), violence detection (mock: random detection).
- [ ] Add permissions for roles.

## Frontend Updates
- [ ] Update Home: Display public complaint feed with media, location, timeline.
- [ ] Update ComplaintForm: Add department selection, media upload, GPS location capture.
- [ ] Update ViolenceDetection: Video recording and submission.
- [ ] Update AuthorityDashboard: Sections for new/pending complaints, accept, set timeline, update progress, upload after-media.
- [ ] Update PoliceDashboard: View violence alerts with location.
- [ ] Add "Switch to Police Mode" for authorities.

## Other
- [ ] Change database to PostgreSQL (update settings.py).
- [ ] Add notifications (in-app for now).
- [ ] Install dependencies, test APIs and frontend integration.
