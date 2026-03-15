import { CommonModule } from '@angular/common';
import { Component, OnInit, inject } from '@angular/core';
import { FormBuilder, ReactiveFormsModule } from '@angular/forms';
import { ActivatedRoute, Router } from '@angular/router';

import { HearingService } from '../../../core/services/hearing.service';
import { UploadService } from '../../../core/services/upload.service';
import { PageHeaderComponent } from '../../../shared/components/page-header/page-header.component';
import { UploadReviewResponse } from '../../../shared/types/api.models';

@Component({
  selector: 'app-hearing-confirmation',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule, PageHeaderComponent],
  template: `
    <section class="page-frame" *ngIf="review; else loadingState">
      <app-page-header
        eyebrow="Hearing Confirmation"
        title="Turn the detected hearing draft into a saved schedule record."
        subtitle="The hearing only becomes part of the matter dashboard after the user confirms or edits the extracted data."
      />

      <section class="panel">
        <div class="panel-grid">
          <div>
            <p class="panel-kicker">Detected from</p>
            <h3>{{ review.document.original_filename }}</h3>
            <p class="muted-text">{{ review.extraction.case_title || 'Untitled matter' }}</p>
          </div>
          <div class="metric-card">
            <span>Detection reason</span>
            <strong>{{ review.hearing_draft.reason || 'Not available' }}</strong>
          </div>
        </div>

        <form [formGroup]="hearingForm" class="field-grid">
          <div class="field-stack">
            <label>Hearing date</label>
            <input type="date" formControlName="hearingDate" />
          </div>
          <div class="field-stack">
            <label>Hearing time</label>
            <input type="time" formControlName="hearingTime" />
          </div>
          <div class="field-stack">
            <label>Purpose</label>
            <input formControlName="purpose" />
          </div>
          <div class="field-stack">
            <label>Location</label>
            <input formControlName="location" placeholder="Courtroom, branch, or hearing room" />
          </div>
        </form>

        <div class="button-row">
          <button class="button-primary" type="button" (click)="saveHearing()" [disabled]="isSubmitting">
            {{ isSubmitting ? 'Saving hearing...' : 'Confirm hearing' }}
          </button>
          <button class="button-secondary" type="button" (click)="skipToMatter()">Skip and open matter dashboard</button>
        </div>
      </section>
    </section>

    <ng-template #loadingState>
      <section class="page-frame">
        <app-page-header eyebrow="Hearing Confirmation" title="Loading hearing draft..." subtitle="Fetching the document review payload from the backend." />
      </section>
    </ng-template>
  `,
  styles: [`
    .panel-kicker {
      margin: 0 0 0.45rem;
      text-transform: uppercase;
      letter-spacing: 0.16em;
      color: var(--accent-deep);
      font-size: 0.74rem;
    }

    h3 {
      margin: 0;
      font-family: var(--font-display);
      font-size: 1.5rem;
    }
  `]
})
export class HearingConfirmationComponent implements OnInit {
  private readonly route = inject(ActivatedRoute);
  private readonly router = inject(Router);
  private readonly formBuilder = inject(FormBuilder);
  private readonly uploadService = inject(UploadService);
  private readonly hearingService = inject(HearingService);

  review: UploadReviewResponse | null = null;
  isSubmitting = false;

  readonly hearingForm = this.formBuilder.group({
    hearingDate: [''],
    hearingTime: [''],
    purpose: [''],
    location: ['']
  });

  ngOnInit(): void {
    const documentId = this.route.snapshot.paramMap.get('id');
    if (!documentId) {
      return;
    }

    this.uploadService.getReview(documentId).subscribe((response) => {
      this.review = response;
      this.hearingForm.patchValue({
        hearingDate: response.hearing_draft.hearing_date || '',
        hearingTime: response.hearing_draft.hearing_time ? String(response.hearing_draft.hearing_time).slice(0, 5) : '',
        purpose: response.hearing_draft.purpose || '',
        location: response.hearing_draft.location || ''
      });
    });
  }

  saveHearing(): void {
    const documentId = this.route.snapshot.paramMap.get('id');
    const matterId = this.route.snapshot.queryParamMap.get('matterId');
    if (!documentId || !matterId) {
      return;
    }

    this.isSubmitting = true;
    this.hearingService.confirmHearing({
      matter_id: Number(matterId),
      document_id: Number(documentId),
      hearing_date: this.hearingForm.value.hearingDate,
      hearing_time: this.hearingForm.value.hearingTime || null,
      purpose: this.hearingForm.value.purpose,
      location: this.hearingForm.value.location
    }).subscribe({
      next: () => {
        this.isSubmitting = false;
        this.router.navigate(['/matters', matterId]);
      },
      error: () => {
        this.isSubmitting = false;
      }
    });
  }

  skipToMatter(): void {
    const matterId = this.route.snapshot.queryParamMap.get('matterId');
    if (matterId) {
      this.router.navigate(['/matters', matterId]);
    }
  }
}
