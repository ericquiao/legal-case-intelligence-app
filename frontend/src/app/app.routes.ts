import { Routes } from '@angular/router';

import { ExtractionReviewComponent } from './features/uploads/extraction-review/extraction-review.component';
import { HearingConfirmationComponent } from './features/hearings/hearing-confirmation/hearing-confirmation.component';
import { MatterDashboardComponent } from './features/matters/matter-dashboard/matter-dashboard.component';
import { MatterListComponent } from './features/matters/matter-list/matter-list.component';
import { UploadInboxComponent } from './features/uploads/upload-inbox/upload-inbox.component';

export const routes: Routes = [
  { path: '', pathMatch: 'full', redirectTo: 'uploads' },
  { path: 'uploads', component: UploadInboxComponent },
  { path: 'uploads/:id/review', component: ExtractionReviewComponent },
  { path: 'hearings/:id/confirm', component: HearingConfirmationComponent },
  { path: 'matters', component: MatterListComponent },
  { path: 'matters/:id', component: MatterDashboardComponent }
];
