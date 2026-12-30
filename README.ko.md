# Sysruna / rolemd

모델과 런타임을 넘나드는 이식형 AI 에이전트 역할·권한·가드레일(`ROLE.md`) 표준 명세 및 오프라인 검증기입니다.

[English README](./README.md) · [`llms.txt`](./llms.txt) · [`llms-full.txt`](./llms-full.txt) · [서비스 매니페스트](./manifest/sysruna-service.json) · [쇼케이스](https://www.sysruna.com/oss/rolemd?lang=ko)

## 핵심 기능
- ISCO-08 국제직업분류 기반 역할 명세 및 산업·관할권 오버레이 지원
- 150라인 토큰 예산·트리거 품질·가드레일을 검사하는 오프라인 린터(`lint.py`)
- 주간 분류체계 및 스코어 트리아지 워크플로우 내장

## 빠른 시작
```bash
pip install git+https://github.com/Sysruna/rolemd.git
```

## 생태계 호환성 및 라이선스
- **독립 실행 우선**: 다른 모듈 없이 단독으로 설치·실행·검증할 수 있습니다.
- **공통 계약**: Draft 2020-12 JSON Schema(`v0.2.2` 바이트 잠금) 및 RFC 9457 Problem Details 준수.
- **MSA 오케스트레이션**: [`Sysruna/ereon`](https://github.com/Sysruna/ereon) 뒤에 표준 HTTP/MCP 인터페이스로 연결됩니다.
- **라이선스 및 기여**: `Apache-2.0` (`git commit -s` DCO 1.1 서명 필수). 보안 제보: [`SECURITY.md`](./SECURITY.md) / `space@sysruna.com`.
