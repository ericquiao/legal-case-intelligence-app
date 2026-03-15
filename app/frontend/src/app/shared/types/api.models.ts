export interface MatterCandidate {
  matter_id: number | null;
  case_title: string | null;
  docket_number: string | null;
  confidence_score: number;
  reason_code: string;
}

export interface ExtractionData {
  document_type: string | null;
  case_title: string | null;
  docket_number: string | null;
  party_names: string[];
  hearing_date: string | null;
  hearing_time: string | null;
  hearing_purpose: string | null;
  extracted_text: string;
  extraction_version: string;
  is_mocked: boolean;
}

export interface HearingDraft {
  detected: boolean;
  hearing_date: string | null;
  hearing_time: string | null;
  purpose: string | null;
  location: string | null;
  confidence_score: number;
  reason: string | null;
}

export interface UploadDocument {
  id: number;
  original_filename: string;
  mime_type: string | null;
  file_size: number;
  upload_status: string;
  created_at: string;
}

export interface UploadReviewResponse {
  document: UploadDocument;
  extraction: ExtractionData;
  matter_suggestion: MatterCandidate;
  alternative_matches: MatterCandidate[];
  hearing_draft: HearingDraft;
}

export interface MatterListItem {
  id: number;
  case_title: string;
  docket_number: string | null;
  case_type: string | null;
  status: string;
  current_stage: string;
  court_agency: string | null;
  branch: string | null;
  updated_at: string;
}

export interface MatterListResponse {
  items: MatterListItem[];
}

export interface MatterDashboardResponse {
  matter: {
    id: number;
    case_title: string;
    docket_number: string | null;
    case_type: string | null;
    court_agency: string | null;
    branch: string | null;
    client_name: string | null;
    opposing_party: string | null;
    status: string;
    current_stage: string;
    notes: string | null;
    updated_at: string;
  };
  recent_documents: Array<{
    document_id: number;
    filename: string;
    document_type: string | null;
    uploaded_at: string;
  }>;
  hearings: Array<{
    id: number;
    hearing_date: string;
    hearing_time: string | null;
    purpose: string | null;
    confirmation_status: string;
    status: string;
  }>;
  activity_summary: {
    total_documents: number;
    total_hearings: number;
    last_updated: string;
  };
}
