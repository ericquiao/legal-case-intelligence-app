import { CommonModule, DatePipe } from '@angular/common';
import { Component, inject } from '@angular/core';
import { Router } from '@angular/router';

import { UploadService } from '../../../core/services/upload.service';
import { PageHeaderComponent } from '../../../shared/components/page-header/page-header.component';
import { UploadReviewResponse } from '../../../shared/types/api.models';

@Component({
  selector: 'app-upload-inbox',
  standalone: true,
  imports: [CommonModule, DatePipe, PageHeaderComponent],
  template: `
    <section class="page-frame">
      <app-page-header
        eyebrow="Upload Workflow"
        title="Drop in a legal document and let the mock intelligence pipeline take first pass."
        subtitle="The MVP accepts a file, generates deterministic OCR/extraction output, suggests a matter, and prepares hearing review without any external services."
      />

      <div class="panel-grid">
        <section class="panel upload-panel">
          <p class="panel-kicker">Upload Inbox</p>
          <h3>Start the happy path</h3>
          <p class="muted-text">
            For the strongest demo, upload a file named like <strong>hearing-notice.pdf</strong>,
            <strong>new-hsac-notice.pdf</strong>, or <strong>labor-position-paper.pdf</strong>.
          </p>

          <label class="upload-dropzone" for="file-input">
            <input id="file-input" type="file" (change)="onFileSelected($event)" />
            <span>{{ selectedFile?.name || 'Choose a document to upload' }}</span>
          </label>

          <div class="button-row">
            <button class="upload-button" type="button" (click)="submitUpload()" [disabled]="!selectedFile || isSubmitting">
              {{ isSubmitting ? 'Processing upload...' : 'Upload and analyze' }}
            </button>
          </div>

          <p class="muted-text" *ngIf="errorMessage">{{ errorMessage }}</p>
        </section>

        <section class="panel">
          <p class="panel-kicker">Recent local activity</p>
          <div class="activity-card" *ngIf="lastReview; else emptyState">
            <strong>{{ lastReview.document.original_filename }}</strong>
            <p>{{ lastReview.extraction.document_type || 'Legal Document' }}</p>
            <span>Processed {{ lastReview.document.created_at | date: 'medium' }}</span>
          </div>
          <ng-template #emptyState>
            <p class="muted-text">No uploads in this browser session yet. Run one upload to populate the workflow.</p>
          </ng-template>
        </section>
      </div>
    </section>
  `,
  styles: [`
    .upload-panel {
      display: grid;
      gap: 1rem;
    }

    .panel-kicker {
      margin: 0;
      text-transform: uppercase;
      letter-spacing: 0.16em;
      color: var(--accent-deep);
      font-size: 0.76rem;
    }

    h3 {
      margin: 0;
      font-family: var(--font-display);
      font-size: 1.6rem;
    }

    .upload-dropzone {
      display: grid;
      place-items: center;
      min-height: 220px;
      border-radius: 28px;
      border: 1px dashed rgba(16, 33, 48, 0.24);
      background:
        linear-gradient(135deg, rgba(180, 138, 34, 0.08), rgba(16, 33, 48, 0.02)),
        repeating-linear-gradient(135deg, rgba(255,255,255,0.35), rgba(255,255,255,0.35) 12px, transparent 12px, transparent 24px);
      text-align: center;
      padding: 1rem;
      cursor: pointer;
    }

    .upload-dropzone input {
      display: none;
    }

    .upload-dropzone span {
      max-width: 18ch;
      font-family: var(--font-display);
      font-size: 1.45rem;
      line-height: 1.2;
    }

    .activity-card {
      display: grid;
      gap: 0.35rem;
      padding: 1rem;
      border-radius: 18px;
      background: linear-gradient(135deg, rgba(16, 33, 48, 0.04), rgba(180, 138, 34, 0.12));
    }

    .activity-card strong {
      font-size: 1rem;
    }

    .activity-card p,
    .activity-card span {
      margin: 0;
      color: var(--ink-soft);
    }
  `]
})
export class UploadInboxComponent {
  private readonly uploadService = inject(UploadService);
  private readonly router = inject(Router);

  selectedFile: File | null = null;
  isSubmitting = false;
  errorMessage = '';
  lastReview: UploadReviewResponse | null = null;

  onFileSelected(event: Event): void {
    const input = event.target as HTMLInputElement;
    this.selectedFile = input.files?.item(0) ?? null;
    this.errorMessage = '';
  }

  submitUpload(): void {
    if (!this.selectedFile || this.isSubmitting) {
      return;
    }
    this.isSubmitting = true;
    this.uploadService.uploadDocument(this.selectedFile).subscribe({
      next: (response) => {
        this.lastReview = response;
        this.isSubmitting = false;
        this.router.navigate(['/uploads', response.document.id, 'review']);
      },
      error: () => {
        this.errorMessage = 'The upload could not be processed. Make sure the backend is running locally.';
        this.isSubmitting = false;
      }
    });
  }
}
