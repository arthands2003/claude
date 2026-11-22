# 아트핸즈 대시보드 백업

아트핸즈 프로젝트 대시보드(claude.ai 아티팩트)의 데이터를 매주 금요일 저녁(한국 시간)에 자동으로 보관하는 비공개 저장소입니다.
Claude 계정에 문제가 생겨도 이 저장소의 백업은 남아 있습니다.

## 폴더 구성
- `backups/YYYY-MM-DD/아트핸즈_대시보드_백업.xlsx` — 엑셀로 바로 열어 볼 수 있는 백업 (항목별 시트)
- `backups/YYYY-MM-DD/data/<항목>.json` — 원본 데이터 (복원용)
- `backups/YYYY-MM-DD/assets/` — 대시보드에 올린 첨부파일 (있을 때만)
- `scripts/build_backup.py` — 백업 정리 스크립트

## 항목 이름
projects 프로젝트 · logs 업무일지 · requests 요청사항 · outs 외주 · posts 공지·노하우 · meetings 회의록 ·
mcomments 회의록 댓글 · materials 자료 · messages 소통 · approvals 결재 · decisions 결재 결과 ·
events 일정 · homeTodos/staffTodos 할 일 · team 직원 명단 · settings 회사 설정 · claudeBackup Claude 대화 백업 목록

## 포함되지 않는 것
- 직원 각자의 "나만 보기" 일정·자료 (본인만 볼 수 있도록 되어 있음)
- 대표 PIN 해시값 (보안상 제외)
