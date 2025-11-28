# 위키 프로젝트 실행 가이드

## 프로젝트 구조
```
django-project/
├── config/          # Django 설정
├── accounts/        # 사용자 관리
├── wiki/            # 위키 문서 시스템
├── discussion/      # 토론 시스템
├── common/          # 공통 유틸리티
├── templates/       # HTML 템플릿
├── static/          # CSS, JS 파일
└── manage.py
```

## 실행 방법

### 1. 가상환경 활성화
```bash
source venv/bin/activate
```

### 2. 서버 실행
```bash
python manage.py runserver
```

### 3. 관리자 계정 생성
```bash
python manage.py createsuperuser
```

### 4. 접속
- 메인: http://127.0.0.1:8000/
- 관리자: http://127.0.0.1:8000/admin/

## 주요 기능

### ✅ 구현된 기능
1. **사용자 관리**
   - 회원가입/로그인
   - 커스텀 유저 모델 (닉네임, 자기소개, 차단 기능)
   - 프로필 페이지

2. **위키 문서**
   - 문서 생성/편집/조회
   - 버전 관리 (PageRevision)
   - 편집 히스토리 조회
   - 문서 잠금 기능
   - 마크다운 렌더링

3. **검색**
   - 제목/내용 검색

4. **토론 시스템**
   - 문서별 토론 스레드
   - 댓글 작성/관리
   - 토론 고정/종료 기능

5. **분류 시스템**
   - 카테고리 생성
   - 계층형 분류 (부모-자식 관계)
   - 문서-카테고리 연결

## 다음 개선 방향

### 🔧 권한 시스템 강화
```python
# 예: 문서 잠금 권한 추가
# accounts/models.py에서
class Meta:
    permissions = [
        ("change_locked_page", "편집 잠긴 문서 수정 가능"),
    ]
```

### 🚀 성능 최적화
- 캐싱 추가 (문서 조회)
- PostgreSQL + Full Text Search
- 이미지 업로드 기능

### 📱 추가 기능
- 최근 변경 문서 목록
- 인기 문서
- 사용자 기여도 통계
- 문서 즐겨찾기
- 리비전 비교(diff)
- 위키 문법 확장

## 개발 팁

### 테스트 데이터 생성
관리자 페이지에서 직접 문서와 카테고리를 만들어보세요!

### 마크다운 예제
```markdown
# 제목 1
## 제목 2

**굵게** *기울임*

- 리스트 1
- 리스트 2

[링크](https://example.com)

| 표 | 제목 |
|---|---|
| 데이터 | 값 |
```
