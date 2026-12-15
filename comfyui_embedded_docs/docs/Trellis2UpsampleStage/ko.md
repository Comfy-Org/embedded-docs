# Trellis2 업샘플 스테이지

이 노드는 shape latent를 고해상도 희소 좌표로 업스케일하고, 대상 해상도에서 두 번째 shape-stage 샘플링 패스를 준비합니다. 생성 중 모델이 사용할 수 있도록 컨디셔닝에 스테이지별 메타데이터를 첨부합니다.

## 입력

| 매개변수 | 설명 | 데이터 타입 | 필수 | 범위 |
|-----------|-------------|-----------|----------|-------|
| `positive` | 업샘플링 스테이지 shape 메타데이터가 첨부되는 positive 컨디셔닝입니다. | CONDITIONING | 예 | |
| `negative` | 업샘플링 스테이지 shape 메타데이터가 첨부되는 negative 컨디셔닝입니다. | CONDITIONING | 예 | |
| `shape_latent` | 첫 번째 shape-stage KSampler에서 출력된 shape latent입니다. | LATENT | 예 | |
| `vae` | shape latent를 고해상도 희소 좌표로 디코딩하는 데 사용되는 Trellis2 VAE입니다. | VAE | 예 | |
| `target_resolution` | 업샘플링된 shape의 복셀 해상도입니다. 높을수록 더 많은 디테일과 더 많은 VRAM을 사용합니다. 기본값: 1024. | INT | 예 | 1024 - 2048 (단계: 128) |

## 출력

| 출력 이름 | 설명 | 데이터 타입 |
|-------------|-------------|-----------|
| `positive` | 업샘플링 스테이지 shape 메타데이터가 첨부된 positive 컨디셔닝입니다. | CONDITIONING |
| `negative` | 업샘플링 스테이지 shape 메타데이터가 첨부된 negative 컨디셔닝입니다. | CONDITIONING |
| `latent` | 대상 해상도에서 두 번째 shape-stage 샘플링 패스를 위해 준비된 0으로 채워진 latent로, 업샘플링된 좌표, 샘플별 좌표 수, 좌표 해상도 메타데이터를 포함합니다. | LATENT |

## 해상도 64의 형상 잠재 표현 사용

구조 디코더는 해상도 32 또는 64의 복셀 격자를 제공합니다. `Trellis2ShapeStage`는 이 격자로 첫 번째 형상 샘플링을 준비합니다. `Trellis2UpsampleStage`는 첫 번째 샘플러가 생성한 형상 잠재 표현에 업샘플링 블록 4개를 적용해, 해상도 32에서는 512 격자를, 해상도 64에서는 1024 격자를 생성합니다. 이 노드는 좌표 스케일을 512로 고정하므로 1024 격자에서는 좌표가 잘못 양자화되어 메시가 손상될 수 있습니다. 512와 1024는 중간 희소 좌표 격자의 크기이며, 반환되는 잠재 표현의 격자 크기가 아닙니다. ComfyUI v0.43.1에서 반환되는 잠재 표현에는 명목 좌표 격자 해상도가 `target_resolution // 16`으로 기록됩니다(예: 1024 → 64).

해상도 64 워크플로에서는 `Trellis2UpsampleStage`와 두 번째 형상 샘플링을 건너뜁니다. 첫 번째 형상 샘플러의 LATENT 출력을 `VaeDecodeShapeTrellis.samples`에, 적합한 TRELLIS.2 VAE를 `VaeDecodeShapeTrellis.vae`에 연결합니다. 업샘플링을 생략하면 결과가 달라질 수 있습니다. 직접 디코딩해도 메시가 매우 조밀할 수 있으므로 메모리를 많이 쓰는 작업 전에 필요에 따라 폴리곤을 줄이세요. 지오메트리만 테스트해서는 텍스처 생성, UV 처리, 4K 베이킹의 성공 여부를 확인할 수 없습니다. 이 좌표 스케일 불일치가 보고된 메모리 부족(OOM)의 유일한 원인인지는 확인되지 않았습니다.

> 이 문서는 AI에 의해 생성되었습니다. 오류를 발견하거나 개선 제안이 있으시면 기여해 주세요! [GitHub에서 편집](https://github.com/Comfy-Org/embedded-docs/blob/main/comfyui_embedded_docs/docs/Trellis2UpsampleStage/ko.md)

---
**Source fingerprint (SHA-256):** `0582579bfab487718d69789de508a5ec243d98a0e06ad7165c406154a64677d6`
