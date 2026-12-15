# Kling 4.5 Draft to Final

Kling 4.5 480p 초안을 동일한 장면, 모션 및 오디오를 유지한 채 1080p의 동일한 영상으로 렌더링합니다. 480p Kling 4.5 Text to Video 또는 Image to Video 실행의 `draft_id` 출력을 제공하거나, 붙여 넣은 초안 ID를 제공하세요. 각 실행은 초안 길이에 대해 1080p 요금으로 다시 과금됩니다.

## 입력

### 공통 입력

| 매개변수 | 설명 | 데이터 타입 | 필수 | 범위 |
|-----------|-------------|-----------|----------|-------|
| `model` | 모델 선택기입니다. `"kling-4.5-preview"`는 초안을 1080p로 최종화합니다. 모델을 선택하면 아래에 해당 입력이 표시됩니다. | DYNAMIC_COMBO | 예 | `"kling-4.5-preview"` |

### kling-4.5-preview 입력

`model`이 `"kling-4.5-preview"`로 설정된 경우 이 입력들이 표시됩니다.

| 매개변수 | 설명 | 데이터 타입 | 필수 | 범위 |
|-----------|-------------|-----------|----------|-------|
| `draft_id` | 480p에서 실행한 Kling 4.5 Text to Video 또는 Image to Video의 `draft_id` 출력 또는 붙여 넣은 초안 ID입니다. 초안을 생성하기 전에 해당 노드의 시드 컨트롤을 고정으로 설정하세요. 이후에 컨트롤을 변경해도 검토한 시드가 복원되지 않으므로, 다음 실행에서는 검토한 초안을 재사용하는 대신 새 초안이 생성됩니다. 초안은 14일 동안 최종화할 수 있습니다. 기본값: 빈 문자열. | STRING | 예 | - |
| `resolution` | 렌더링된 최종 영상의 해상도입니다. Kling 4.5 Draft to Final은 1080p만 렌더링합니다. | COMBO | 예 | `"1080p"` |

**제약 사항 및 동작:**

* `draft_id`는 비어 있지 않은 문자열이어야 합니다.
* 초안은 생성된 후 14일 동안 최종화할 수 있습니다.

## 출력

| 출력 이름 | 설명 | 데이터 타입 |
|-------------|-------------|-----------|
| `video` | 생성된 영상으로, 작업이 완료되면 제공자로부터 다운로드됩니다. | VIDEO |

> 이 문서는 AI에 의해 생성되었습니다. 오류를 발견하거나 개선 제안이 있으시면 기여해 주세요! [GitHub에서 편집](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Kling45DraftToFinalNode/ko.md)

---
**Source fingerprint (SHA-256):** `3b717e33919589b86b6da0ce1d31e932a4bca1b87c6b5c161ad786dcbac594e2`
