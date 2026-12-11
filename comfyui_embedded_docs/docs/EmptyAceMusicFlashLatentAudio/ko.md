# Empty ACE Music Flash Latent Audio

ACE Music v1 Flash 모델을 위해 요청된 초 수에 맞춰 크기가 지정된 빈 오디오 잠재(latent)를 생성합니다. 잠재(latent)가 필요한 위치에 연결하면 샘플러와 디코더가 ACE Music Flash Generate Music에서 생성된 음악 길이와 일치하는 캔버스에서 작동합니다.

## 입력

| 매개변수 | 설명 | 데이터 타입 | 필수 | 범위 |
|-----------|-------------|-----------|----------|-------|
| `seconds` | 오디오 잠재의 길이(초)입니다(기본값: 30). | FLOAT | 예 | 0.04 ~ 600 (단계: 0.04) |
| `batch_size` | 배치 내 잠재 샘플의 개수입니다(기본값: 1). | INT | 예 | 1 ~ 4096 |

## 출력

| 출력 이름 | 설명 | 데이터 타입 |
|-------------|-------------|-----------|
| `LATENT` | 128개 채널과 오디오 1/25초당 1프레임으로 구성된 빈 오디오 잠재입니다. | LATENT |

> 이 문서는 AI에 의해 생성되었습니다. 오류를 발견하거나 개선 제안이 있으시면 기여해 주세요! [GitHub에서 편집](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/EmptyAceMusicFlashLatentAudio/ko.md)

---
**Source fingerprint (SHA-256):** `4a22e55b49ddae5fd02170fb7a32fa9affa95b0a47f1dbe6a99b38bdd71bbb8d`
