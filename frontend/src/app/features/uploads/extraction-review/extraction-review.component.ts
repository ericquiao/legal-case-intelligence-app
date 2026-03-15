import { CommonModule } from '@angular/common';
import { Component, OnInit, inject } from '@angular/core';
import { FormBuilder, ReactiveFormsModule } from '@angular/forms';
import { ActivatedRoute, Router } from '@angular/router';

import { MatterService } from '../../../core/services/matter.service';
import { UploadService } from '../../../core/services/upload.service';
import { PageHeaderComponent } from '../../../shared/components/page-header/page-header.component';
import { StatusBadgeComponent } from '../../../shared/components/status-badge/status-badge.component';
import { MatterListItem, UploadReviewResponse } from '../../../shared/types/api.models';

@Component({
  selector: 'app-extraction-review',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule, PageHeaderComponent, StatusBadgeComponent],
  template: `
    <section class="page-frame" *ngIf="review; else loadingState">
      <app-page-header
        eyebrow="Extraction Review"
        title="Inspect the mocked OCR result before the file becomes part of the matter history."
        subtitle="This screen shows the deterministic extraction, matter suggestion, and hearing draft that the user confirms before anything becomes operational truth."
      />

      <div class="panel-grid">
        <section class="panel">
          <div class="section-head">
            <div>
              <p class="panel-kicker">Document</p>
              <h3>{{ review.document.original_filename }}</h3>
            </div>
            <app-status-badge [label]="review.extraction.is_mocked ? 'Mock extraction' : 'Live extraction'" tone="warn" />
          </div>
          <div class="metric-grid">
            <article class="metric-card">
              <span>Document type</span>
              <strong>{{ review.extraction.document_type || 'Unknown' }}</strong>
            </article>
            <article class="metric-card">
              <span>Case title</span>
              <strong>{{ review.extraction.case_title || 'Not detected' }}</strong>
            </article>
            <article class="metric-card">
              <span>Docket number</span>
              <strong>{{ review.extraction.docket_number || 'Not detected' }}</strong>
            </article>
          </div>
          <div class="ocr-block">
            <p class="panel-kicker">Mock OCR text</p>
            <p>{{ review.extraction.extracted_text }}</p>
          </div>
        </section>

        <section class="panel">
          <p class="panel-kicker">Matter suggestion</p>
          <div class="suggestion-card" *ngIf="review.matter_suggestion.matter_id; else noMatch">
            <h3>{{ review.matter_suggestion.case_title }}</h3>
            <p>{{ review.matter_suggestion.docket_number }}</p>
            <span>{{ review.matter_suggestion.reason_code }} · {{ review.matter_suggestion.confidence_score | number: '1.0-2' }}</span>
          </div>
          <ng-template #noMatch>
            <p class="muted-text">No confident match was found. Create a matter from the extracted fields below.</p>
          </ng-template>

          <form [formGroup]="matterForm" class="field-grid">
            <div class="field-stack">
              <label>Use existing matter</label>
              <select formControlName="matterId">
                <option [ngValue]="null">Create new matter</option>
                <option *ngFor="let matter of matters" [ngValue]="matter.id">
                  {{ matter.case_title }}{{ matter.docket_number ? ' · ' + matter.docket_number : '' }}
                </option>
              </select>
            </div>
            <div class="field-stack">
              <label>Case title</label>
              <input formControlName="caseTitle" />
            </div>
            <div class="field-stack">
              <label>Docket number</label>
              <input formControlName="docketNumber" />
            </div>
            <div class="field-stack">
              <label>Case type</label>
              <input formControlName="caseType" placeholder="Criminal, Labor, HSAC..." />
            </div>
          </form>

          <div class="button-row">
            <button class="button-primary" type="button" (click)="confirmMatter()" [disabled]="isSubmitting">
              {{ isSubmitting ? 'Saving matter link...' : 'Confirm matter and continue' }}
            </button>
          </div>
        </section>
      </div>
    </section>

    <ng-template #loadingState>
      <section class="page-frame">
        <app-page-header eyebrow="Extraction Review" title="Loading uploaded document..." subtitle="Pulling the stored review payload from the local API." />
      </section>
    </ng-template>
  `,
  styles: [`
    .section-head {
      display: flex;
      justify-content: space-between;
      gap: 1rem;
      align-items: start;
    }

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

    .ocr-block {
      margin-top: 1rem;
      padding: 1rem;
      border-radius: 18px;
      background: rgba(16, 33, 48, 0.04);
    }

    .ocr-block p:last-child {
      margin: 0;
      line-height: 1.7;
      color: var(--ink-soft);
    }

    .suggestion-card {
      padding: 1rem;
      border-radius: 18px;
      background: linear-gradient(135deg, rgba(180, 138, 34, 0.12), rgba(16, 33, 48, 0.03));
      margin-bottom: 1rem;
    }

    .suggestion-card p,
    .suggestion-card span {
      margin: 0.45rem 0 0;
      color: var(--ink-soft);
    }
  `]
})
export class ExtractionReviewComponent implements OnInit {
  private readonly route = inject(ActivatedRoute);
  private readonly router = inject(Router);
  private readonly uploadService = inject(UploadService);
  private readonly matterService = inject(MatterService);
  private readonly formBuilder = inject(FormBuilder);

  review: UploadReviewResponse | null = null;
  matters: MatterListItem[] = [];
  isSubmitting = false;

  readonly matterForm = this.formBuilder.group({
    matterId: [null as number | null],
    caseTitle: [''],
    docketNumber: [''],
    caseType: ['']
  });

  ngOnInit(): void {
    const documentId = this.route.snapshot.paramMap.get('id');
    if (!documentId) {
      return;
    }

    this.matterService.listMatters().subscribe((response) => {
      this.matters = response.items;
    });

    this.uploadService.getReview(documentId).subscribe((response) => {
      this.review = response;
      this.matterForm.patchValue({
        matterId: response.matter_suggestion.matter_id,
        caseTitle: response.extraction.case_title || '',
        docketNumber: response.extraction.docket_number || '',
        caseType: response.matter_suggestion.reason_code === 'no_match' ? 'Unspecified' : ''
      });
    });
  }

  confirmMatter(): void {
    const documentId = this.route.snapshot.paramMap.get('id');
    if (!documentId) {
      return;
    }

    const matterId = this.matterForm.value.matterId;
    const payload = matterId
      ? { matter_id: matterId }
      : {
          create_new: true,
          case_title: this.matterForm.value.caseTitle,
          docket_number: this.matterForm.value.docketNumber,
          case_type: this.matterForm.value.caseType
        };

    this.isSubmitting = true;
    this.uploadService.confirmMatter(documentId, payload).subscribe({
      next: (response) => {
        this.isSubmitting = false;
        if (response.hearing_detected) {
          this.router.navigate(['/hearings', documentId, 'confirm'], {
            queryParams: { matterId: response.matter_id }
          });
        } else {
          this.router.navigate(['/matters', response.matter_id]);
        }
      },
      error: () => {
        this.isSubmitting = false;
      }
    });
  }
}
