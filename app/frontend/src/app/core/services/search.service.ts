import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

import { ApiService } from './api.service';

@Injectable({ providedIn: 'root' })
export class SearchService {
  private readonly http = inject(HttpClient);
  private readonly api = inject(ApiService);

  search(query: string): Observable<{
    matters: Array<{ id: number; case_title: string }>;
    documents: Array<{ id: number; filename: string }>;
  }> {
    return this.http.get<{
      matters: Array<{ id: number; case_title: string }>;
      documents: Array<{ id: number; filename: string }>;
    }>(`${this.api.baseUrl}/search?q=${encodeURIComponent(query)}`);
  }
}
