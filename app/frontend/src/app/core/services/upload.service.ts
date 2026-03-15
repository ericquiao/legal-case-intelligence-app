import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

import { ApiService } from './api.service';
import { UploadReviewResponse } from '../../shared/types/api.models';

@Injectable({ providedIn: 'root' })
export class UploadService {
  private readonly http = inject(HttpClient);
  private readonly api = inject(ApiService);

  uploadDocument(file: File): Observable<UploadReviewResponse> {
    const formData = new FormData();
    formData.append('file', file);
    return this.http.post<UploadReviewResponse>(`${this.api.baseUrl}/uploads`, formData);
  }

  getReview(documentId: string): Observable<UploadReviewResponse> {
    return this.http.get<UploadReviewResponse>(`${this.api.baseUrl}/uploads/${documentId}/review`);
  }

  confirmMatter(
    documentId: string,
    payload: Record<string, unknown>
  ): Observable<{ matter_id: number; next_step: string; hearing_detected: boolean }> {
    return this.http.post<{ matter_id: number; next_step: string; hearing_detected: boolean }>(
      `${this.api.baseUrl}/uploads/${documentId}/confirm-matter`,
      payload
    );
  }
}
