# 위키 프로젝트 개발 문서

## 📋 목차
- [프로젝트 개요](#프로젝트-개요)
- [요구사항 명세서](#요구사항-명세서)
- [개발 과정](#개발-과정)
- [프로젝트 구조](#프로젝트-구조)
- [기능 설명](#기능-설명)
- [API 명세](#api-명세)
- [데이터베이스 설계](#데이터베이스-설계)
- [설치 및 실행](#설치-및-실행)

---

## 프로젝트 개요

### 프로젝트명
**Django Wiki System** - 나무위키/SCP 위키 스타일 위키 시스템

### 목적
사용자들이 자유롭게 문서를 작성하고 편집할 수 있으며, 모든 변경 이력을 추적하고, 문서별 토론을 진행할 수 있는 협업형 위키 플랫폼 구축

### 기술 스택
- **Backend**: Django 5.2.8
- **Database**: SQLite3 (개발용)
- **Template Engine**: Django Templates
- **Markup**: Markdown (python-markdown)
- **Language**: Python 3.13

### 주요 특징
- ✅ 완전한 문서 버전 관리 시스템
- ✅ 한글 URL 지원
- ✅ 실시간 마크다운 렌더링
- ✅ 문서별 토론 시스템
- ✅ 사용자 권한 관리
- ✅ 계층형 카테고리 시스템

---

## 요구사항 명세서

### 1. 기능적 요구사항

#### 1.1 사용자 관리 (accounts)
- **FR-001**: 사용자는 이메일과 비밀번호로 회원가입할 수 있어야 한다
- **FR-002**: 사용자는 로그인/로그아웃할 수 있어야 한다
- **FR-003**: 사용자는 닉네임과 자기소개를 설정할 수 있어야 한다
- **FR-004**: 관리자는 사용자를 차단할 수 있어야 한다
- **FR-005**: 사용자는 자신의 프로필 페이지를 가져야 한다
- **FR-006**: 프로필에는 작성한 문서 편집 이력과 토론 참여 이력이 표시되어야 한다

#### 1.2 문서 관리 (wiki)
- **FR-101**: 로그인한 사용자는 새 문서를 생성할 수 있어야 한다
- **FR-102**: 모든 사용자는 문서를 조회할 수 있어야 한다
- **FR-103**: 로그인한 사용자는 문서를 편집할 수 있어야 한다
- **FR-104**: 문서 편집 시 편집 요약을 입력할 수 있어야 한다
- **FR-105**: 모든 편집 이력이 저장되어야 한다 (버전 관리)
- **FR-106**: 사용자는 문서의 이전 버전을 조회할 수 있어야 한다
- **FR-107**: 문서는 마크다운 형식으로 작성되어야 한다
- **FR-108**: 문서 제목과 내용으로 검색할 수 있어야 한다
- **FR-109**: 관리자는 문서를 잠글 수 있어야 한다
- **FR-110**: 문서 조회수가 자동으로 집계되어야 한다
- **FR-111**: 문서는 한글 제목과 URL을 지원해야 한다

#### 1.3 카테고리 관리
- **FR-201**: 관리자는 카테고리를 생성할 수 있어야 한다
- **FR-202**: 카테고리는 계층 구조를 가질 수 있어야 한다 (부모-자식)
- **FR-203**: 하나의 문서는 여러 카테고리에 속할 수 있어야 한다

#### 1.4 토론 시스템 (discussion)
- **FR-301**: 로그인한 사용자는 문서별로 토론을 시작할 수 있어야 한다
- **FR-302**: 사용자는 토론에 댓글을 작성할 수 있어야 한다
- **FR-303**: 관리자는 토론을 종료할 수 있어야 한다
- **FR-304**: 관리자는 토론을 상단에 고정할 수 있어야 한다
- **FR-305**: 댓글 삭제 시 "삭제된 댓글"로 표시되어야 한다

### 2. 비기능적 요구사항

#### 2.1 성능
- **NFR-001**: 문서 조회 응답 시간은 1초 이내여야 한다
- **NFR-002**: 동시 사용자 100명을 지원해야 한다

#### 2.2 보안
- **NFR-101**: 모든 폼은 CSRF 보호를 적용해야 한다
- **NFR-102**: 비밀번호는 암호화되어 저장되어야 한다
- **NFR-103**: 로그아웃은 POST 메서드만 허용해야 한다

#### 2.3 사용성
- **NFR-201**: 반응형 웹 디자인을 지원해야 한다
- **NFR-202**: 직관적인 네비게이션을 제공해야 한다
- **NFR-203**: 에러 메시지는 사용자 친화적이어야 한다

---

## 개발 과정

### Phase 1: 프로젝트 설정 (Setup)

#### 1.1 환경 구성
```bash
# 가상환경 생성 및 활성화
python3 -m venv venv
source venv/bin/activate

# Django 및 의존성 설치
pip install django markdown
```

#### 1.2 Django 프로젝트 생성
```bash
# 프로젝트 생성
django-admin startproject config .

# 앱 생성
python manage.py startapp accounts
python manage.py startapp wiki
python manage.py startapp discussion
python manage.py startapp common
```

#### 1.3 디렉토리 구조 생성
```bash
mkdir -p templates/wiki templates/accounts templates/discussion
mkdir -p static/css static/js
```

### Phase 2: 모델 설계 및 구현

#### 2.1 accounts 앱
- **User 모델**: AbstractUser 상속, 커스텀 필드 추가
  - `nickname`: 닉네임
  - `bio`: 자기소개
  - `is_banned`: 차단 여부
  - `created_at`: 가입일

#### 2.2 wiki 앱
- **Page 모델**: 문서 메타데이터
  - `title`: 제목
  - `slug`: URL용 슬러그 (한글 지원)
  - `is_locked`: 편집 잠금
  - `view_count`: 조회수

- **PageRevision 모델**: 문서 버전
  - `page`: 문서 외래키
  - `content`: 내용
  - `summary`: 편집 요약
  - `author`: 작성자
  - `is_minor`: 사소한 편집 여부

- **Category 모델**: 카테고리
  - `name`: 분류명
  - `parent`: 부모 카테고리 (자기참조)

- **PageCategory 모델**: 문서-카테고리 다대다 관계

#### 2.3 discussion 앱
- **Thread 모델**: 토론 스레드
  - `page`: 문서 외래키
  - `title`: 토론 제목
  - `is_closed`: 종료 여부
  - `is_pinned`: 고정 여부

- **Post 모델**: 토론 댓글
  - `thread`: 스레드 외래키
  - `content`: 댓글 내용
  - `is_deleted`: 삭제 여부

### Phase 3: URL 라우팅 설계

#### 3.1 메인 URL 구조
```python
# config/urls.py
urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('wiki/', include('wiki.urls')),
    path('discussion/', include('discussion.urls')),
    path('', RedirectView.as_view(url='/wiki/')),
]
```

#### 3.2 위키 URL 패턴
- `/wiki/` - 문서 목록
- `/wiki/create/` - 문서 생성
- `/wiki/search/` - 검색
- `/wiki/<slug>/` - 문서 상세
- `/wiki/<slug>/edit/` - 문서 편집
- `/wiki/<slug>/history/` - 편집 히스토리
- `/wiki/<slug>/history/<id>/` - 특정 리비전

### Phase 4: 뷰(View) 구현

#### 4.1 클래스 기반 뷰 (CBV)
- `PageListView`: 문서 목록 (ListView)
- `PageDetailView`: 문서 상세 (DetailView)
- `PageHistoryView`: 편집 히스토리 (ListView)
- `PageRevisionDetailView`: 리비전 상세 (DetailView)

#### 4.2 함수 기반 뷰 (FBV)
- `page_create`: 문서 생성
- `page_edit`: 문서 편집
- `search`: 검색
- `thread_create`: 토론 생성
- `post_create`: 댓글 작성

### Phase 5: 템플릿 구현

#### 5.1 베이스 템플릿
- `base.html`: 공통 레이아웃
  - 헤더 (네비게이션, 검색)
  - 메시지 표시
  - 푸터

#### 5.2 위키 템플릿
- `page_list.html`: 문서 목록
- `page_detail.html`: 문서 상세 + 렌더링된 마크다운
- `page_create.html`: 문서 생성 폼
- `page_edit.html`: 문서 편집 폼
- `page_history.html`: 편집 히스토리
- `search.html`: 검색 결과

#### 5.3 계정 템플릿
- `login.html`: 로그인
- `signup.html`: 회원가입
- `profile.html`: 사용자 프로필

#### 5.4 토론 템플릿
- `thread_list.html`: 토론 목록
- `thread_create.html`: 토론 생성
- `thread_detail.html`: 토론 상세 + 댓글

### Phase 6: 스타일링

#### 6.1 CSS 구현
- 반응형 디자인
- 나무위키 스타일 색상 테마
- 위키 콘텐츠 스타일링
- 폼 및 버튼 스타일

### Phase 7: 유틸리티 구현

#### 7.1 마크다운 렌더링
```python
# common/utils.py
def render_wiki_content(raw_text: str) -> str:
    md = markdown.Markdown(extensions=[
        'tables', 'fenced_code', 'codehilite',
        'toc', 'nl2br', 'sane_lists'
    ])
    return md.convert(raw_text)
```

### Phase 8: 관리자 페이지 커스터마이징

- User 관리: 차단 기능, 권한 설정
- Page 관리: 문서 잠금, 리비전 인라인
- Thread 관리: 토론 종료/고정

### Phase 9: 마이그레이션 및 테스트

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### Phase 10: 버그 수정 및 개선

#### 10.1 한글 URL 지원
- 문제: SlugField가 한글 미지원
- 해결: CharField로 변경, URL 패턴 `<str:slug>`로 수정

#### 10.2 로그아웃 메서드 이슈
- 문제: GET 요청으로 로그아웃 시도 시 405 에러
- 해결: 로그아웃을 POST 폼으로 변경

---

## 프로젝트 구조

```
django-project/
├── config/                 # Django 설정
│   ├── __init__.py
│   ├── settings.py        # 프로젝트 설정
│   ├── urls.py            # 메인 URL 라우팅
│   ├── wsgi.py
│   └── asgi.py
│
├── accounts/              # 사용자 관리 앱
│   ├── migrations/
│   ├── __init__.py
│   ├── models.py          # User 모델
│   ├── views.py           # 회원가입, 프로필
│   ├── forms.py           # SignUpForm
│   ├── urls.py            # accounts URL
│   └── admin.py           # User 관리자
│
├── wiki/                  # 위키 문서 앱
│   ├── migrations/
│   ├── __init__.py
│   ├── models.py          # Page, PageRevision, Category
│   ├── views.py           # 문서 CRUD, 검색
│   ├── forms.py           # 문서 생성/편집 폼
│   ├── urls.py            # wiki URL
│   └── admin.py           # 문서 관리자
│
├── discussion/            # 토론 시스템 앱
│   ├── migrations/
│   ├── __init__.py
│   ├── models.py          # Thread, Post
│   ├── views.py           # 토론/댓글 CRUD
│   ├── forms.py           # 토론/댓글 폼
│   ├── urls.py            # discussion URL
│   └── admin.py           # 토론 관리자
│
├── common/                # 공통 유틸리티
│   ├── __init__.py
│   └── utils.py           # 마크다운 렌더링
│
├── templates/             # HTML 템플릿
│   ├── base.html          # 베이스 템플릿
│   ├── wiki/
│   │   ├── page_list.html
│   │   ├── page_detail.html
│   │   ├── page_create.html
│   │   ├── page_edit.html
│   │   ├── page_history.html
│   │   ├── page_revision_detail.html
│   │   └── search.html
│   ├── accounts/
│   │   ├── login.html
│   │   ├── signup.html
│   │   └── profile.html
│   └── discussion/
│       ├── thread_list.html
│       ├── thread_create.html
│       └── thread_detail.html
│
├── static/                # 정적 파일
│   ├── css/
│   │   └── style.css      # 메인 스타일시트
│   └── js/
│
├── venv/                  # 가상환경
├── db.sqlite3             # 데이터베이스
├── manage.py              # Django 관리 스크립트
├── requirements.txt       # 의존성 목록
└── README.md              # 실행 가이드
```

---

## 기능 설명

### 1. 사용자 관리 (accounts)

#### 1.1 회원가입
- **경로**: `/accounts/signup/`
- **기능**: 새 사용자 계정 생성
- **입력**: 사용자명, 이메일, 닉네임(선택), 비밀번호
- **검증**: 
  - 사용자명 중복 체크
  - 비밀번호 강도 검증
  - 이메일 형식 검증

#### 1.2 로그인/로그아웃
- **로그인**: `/accounts/login/`
- **로그아웃**: `/accounts/logout/` (POST only)
- **리다이렉트**: 로그인 후 문서 목록으로 이동

#### 1.3 프로필
- **경로**: `/accounts/profile/<username>/`
- **표시 정보**:
  - 닉네임, 가입일, 자기소개
  - 최근 편집한 문서 10개
  - 최근 작성한 토론 댓글 10개

### 2. 문서 관리 (wiki)

#### 2.1 문서 목록
- **경로**: `/wiki/`
- **기능**: 전체 문서 목록 표시 (페이지네이션)
- **정보**: 제목, 조회수, 최종 수정일, 잠금 상태

#### 2.2 문서 조회
- **경로**: `/wiki/<slug>/`
- **기능**:
  - 마크다운 렌더링하여 HTML로 표시
  - 조회수 자동 증가
  - 최신 리비전 표시
  - 탭: 문서 / 히스토리 / 토론

#### 2.3 문서 생성
- **경로**: `/wiki/create/`
- **권한**: 로그인 필요
- **기능**:
  - 제목, 내용(마크다운), 편집 요약 입력
  - 자동으로 slug 생성 (한글 지원)
  - 첫 리비전 자동 생성

#### 2.4 문서 편집
- **경로**: `/wiki/<slug>/edit/`
- **권한**: 로그인 필요, 잠긴 문서는 관리자만 편집
- **기능**:
  - 기존 내용 불러오기
  - 편집 요약, 사소한 편집 표시
  - 새 리비전 생성

#### 2.5 편집 히스토리
- **경로**: `/wiki/<slug>/history/`
- **기능**:
  - 모든 리비전 목록 (최신순)
  - 작성자, 일시, 편집 요약 표시
  - 각 리비전 클릭 시 상세 보기

#### 2.6 리비전 상세
- **경로**: `/wiki/<slug>/history/<revision_id>/`
- **기능**: 특정 시점의 문서 내용 조회

#### 2.7 검색
- **경로**: `/wiki/search/?q=<query>`
- **기능**:
  - 제목 또는 내용에서 검색 (대소문자 무시)
  - 최대 50개 결과 표시

### 3. 카테고리 (관리자 전용)

#### 3.1 카테고리 생성
- **위치**: 관리자 페이지
- **기능**: 계층형 카테고리 구조 생성
- **예시**: "프로그래밍" > "Python" > "Django"

#### 3.2 문서 분류
- **위치**: 관리자 페이지
- **기능**: 문서를 하나 이상의 카테고리에 연결

### 4. 토론 시스템 (discussion)

#### 4.1 토론 목록
- **경로**: `/discussion/<page_slug>/`
- **기능**:
  - 해당 문서의 모든 토론 스레드 표시
  - 고정 토론 상단 표시
  - 댓글 수 표시

#### 4.2 토론 생성
- **경로**: `/discussion/<page_slug>/create/`
- **권한**: 로그인 필요
- **기능**:
  - 토론 제목, 첫 댓글 작성
  - 자동으로 첫 댓글 생성

#### 4.3 토론 상세
- **경로**: `/discussion/thread/<thread_id>/`
- **기능**:
  - 모든 댓글 표시 (시간순)
  - 댓글 작성 폼 (로그인 시)
  - 종료된 토론은 댓글 작성 불가

#### 4.4 댓글 작성
- **경로**: `/discussion/thread/<thread_id>/post/`
- **권한**: 로그인 필요
- **기능**: 토론에 댓글 추가

---

## API 명세

### 인증
이 프로젝트는 Django Session 기반 인증을 사용합니다.
- 로그인: `POST /accounts/login/`
- 로그아웃: `POST /accounts/logout/`

---

### Accounts API

#### 1. 회원가입
```http
POST /accounts/signup/
Content-Type: application/x-www-form-urlencoded

username=testuser&email=test@example.com&nickname=테스터&password1=secure123&password2=secure123
```

**Response**: 302 Redirect → `/wiki/`

---

#### 2. 로그인
```http
POST /accounts/login/
Content-Type: application/x-www-form-urlencoded

username=testuser&password=secure123
```

**Response**: 302 Redirect → `/wiki/`

---

#### 3. 프로필 조회
```http
GET /accounts/profile/{username}/
```

**Response**: HTML (프로필 페이지)

---

### Wiki API

#### 1. 문서 목록 조회
```http
GET /wiki/
GET /wiki/?page=2
```

**Response**: HTML (문서 목록, 페이지네이션)

---

#### 2. 문서 상세 조회
```http
GET /wiki/{slug}/
```

**Example**:
```http
GET /wiki/Django-시작하기/
```

**Response**: HTML (렌더링된 마크다운 문서)

---

#### 3. 문서 생성
```http
POST /wiki/create/
Content-Type: application/x-www-form-urlencoded

title=Django 기초&content=# Django란?&summary=문서 생성
```

**Response**: 302 Redirect → `/wiki/{slug}/`

---

#### 4. 문서 편집
```http
POST /wiki/{slug}/edit/
Content-Type: application/x-www-form-urlencoded

content=# 수정된 내용&summary=내용 업데이트&is_minor=false
```

**Response**: 302 Redirect → `/wiki/{slug}/`

---

#### 5. 편집 히스토리 조회
```http
GET /wiki/{slug}/history/
GET /wiki/{slug}/history/?page=2
```

**Response**: HTML (리비전 목록)

---

#### 6. 특정 리비전 조회
```http
GET /wiki/{slug}/history/{revision_id}/
```

**Example**:
```http
GET /wiki/Django-시작하기/history/5/
```

**Response**: HTML (특정 시점의 문서 내용)

---

#### 7. 문서 검색
```http
GET /wiki/search/?q={query}
```

**Example**:
```http
GET /wiki/search/?q=Django
```

**Response**: HTML (검색 결과 목록)

---

### Discussion API

#### 1. 토론 목록 조회
```http
GET /discussion/{page_slug}/
```

**Example**:
```http
GET /discussion/Django-시작하기/
```

**Response**: HTML (토론 스레드 목록)

---

#### 2. 토론 생성
```http
POST /discussion/{page_slug}/create/
Content-Type: application/x-www-form-urlencoded

title=Django 설치 방법&first_post=가상환경 설정이 필요한가요?
```

**Response**: 302 Redirect → `/discussion/thread/{thread_id}/`

---

#### 3. 토론 상세 조회
```http
GET /discussion/thread/{thread_id}/
```

**Example**:
```http
GET /discussion/thread/1/
```

**Response**: HTML (토론 + 모든 댓글)

---

#### 4. 댓글 작성
```http
POST /discussion/thread/{thread_id}/post/
Content-Type: application/x-www-form-urlencoded

content=네, 가상환경 사용을 추천합니다.
```

**Response**: 302 Redirect → `/discussion/thread/{thread_id}/`

---

### Admin API

Django 기본 관리자 인터페이스 사용:

```http
GET /admin/
POST /admin/login/
```

**관리 가능한 모델**:
- `accounts.User` - 사용자 관리
- `wiki.Page` - 문서 관리
- `wiki.PageRevision` - 리비전 관리
- `wiki.Category` - 카테고리 관리
- `wiki.PageCategory` - 문서-카테고리 연결
- `discussion.Thread` - 토론 스레드 관리
- `discussion.Post` - 댓글 관리

---

## 데이터베이스 설계

### ERD (Entity Relationship Diagram)

```
┌─────────────────┐
│      User       │
├─────────────────┤
│ id (PK)         │
│ username        │
│ email           │
│ password        │
│ nickname        │
│ bio             │
│ is_banned       │
│ created_at      │
└─────────────────┘
        │
        │ 1:N
        ├──────────────────┐
        │                  │
        ▼                  ▼
┌─────────────────┐  ┌─────────────────┐
│      Page       │  │  PageRevision   │
├─────────────────┤  ├─────────────────┤
│ id (PK)         │  │ id (PK)         │
│ title           │◄─┤ page_id (FK)    │
│ slug            │  │ content         │
│ is_locked       │  │ summary         │
│ view_count      │  │ author_id (FK)  │
│ created_at      │  │ created_at      │
│ updated_at      │  │ is_minor        │
└─────────────────┘  └─────────────────┘
        │
        │ N:M
        │
        ▼
┌─────────────────┐  ┌─────────────────┐
│  PageCategory   │  │    Category     │
├─────────────────┤  ├─────────────────┤
│ id (PK)         │  │ id (PK)         │
│ page_id (FK)    │  │ name            │
│ category_id(FK) ├─►│ slug            │
│ added_at        │  │ parent_id (FK)  │◄┐
└─────────────────┘  │ description     │ │
                     └─────────────────┘ │
                              │          │
                              └──────────┘
                              Self-Reference

┌─────────────────┐
│      Thread     │
├─────────────────┤
│ id (PK)         │
│ page_id (FK)    │───► Page
│ title           │
│ created_by(FK)  │───► User
│ is_closed       │
│ is_pinned       │
│ created_at      │
└─────────────────┘
        │
        │ 1:N
        ▼
┌─────────────────┐
│      Post       │
├─────────────────┤
│ id (PK)         │
│ thread_id (FK)  │
│ author_id (FK)  │───► User
│ content         │
│ created_at      │
│ edited_at       │
│ is_deleted      │
└─────────────────┘
```

### 테이블 상세 설명

#### accounts_user
| 필드 | 타입 | 설명 |
|------|------|------|
| id | BigInteger (PK) | 사용자 ID |
| username | String(150) | 사용자명 (고유) |
| email | String(254) | 이메일 |
| password | String(128) | 암호화된 비밀번호 |
| nickname | String(50) | 닉네임 |
| bio | Text | 자기소개 |
| is_banned | Boolean | 차단 여부 |
| created_at | DateTime | 가입일 |

#### wiki_page
| 필드 | 타입 | 설명 |
|------|------|------|
| id | BigInteger (PK) | 문서 ID |
| title | String(255) | 제목 (고유) |
| slug | String(255) | URL 슬러그 (고유, 한글 지원) |
| is_locked | Boolean | 편집 잠금 |
| view_count | Integer | 조회수 |
| created_at | DateTime | 생성일 |
| updated_at | DateTime | 최종 수정일 |

#### wiki_pagerevision
| 필드 | 타입 | 설명 |
|------|------|------|
| id | BigInteger (PK) | 리비전 ID |
| page_id | BigInteger (FK) | 문서 ID |
| content | Text | 문서 내용 |
| summary | String(255) | 편집 요약 |
| author_id | BigInteger (FK) | 작성자 ID |
| created_at | DateTime | 생성일 |
| is_minor | Boolean | 사소한 편집 |

#### wiki_category
| 필드 | 타입 | 설명 |
|------|------|------|
| id | BigInteger (PK) | 카테고리 ID |
| name | String(100) | 분류명 (고유) |
| slug | String(100) | URL 슬러그 (고유) |
| parent_id | BigInteger (FK) | 부모 카테고리 ID |
| description | Text | 설명 |

#### discussion_thread
| 필드 | 타입 | 설명 |
|------|------|------|
| id | BigInteger (PK) | 스레드 ID |
| page_id | BigInteger (FK) | 문서 ID |
| title | String(255) | 토론 제목 |
| created_by_id | BigInteger (FK) | 작성자 ID |
| is_closed | Boolean | 종료 여부 |
| is_pinned | Boolean | 고정 여부 |
| created_at | DateTime | 생성일 |

#### discussion_post
| 필드 | 타입 | 설명 |
|------|------|------|
| id | BigInteger (PK) | 댓글 ID |
| thread_id | BigInteger (FK) | 스레드 ID |
| author_id | BigInteger (FK) | 작성자 ID |
| content | Text | 댓글 내용 |
| created_at | DateTime | 작성일 |
| edited_at | DateTime | 수정일 |
| is_deleted | Boolean | 삭제 여부 |

---

## 설치 및 실행

### 1. 저장소 클론 (또는 프로젝트 이동)
```bash
cd /Users/suyeong/Desktop/temp_workspace/django-project
```

### 2. 가상환경 활성화
```bash
source venv/bin/activate
```

### 3. 의존성 확인
```bash
pip list
# Django 5.2.8
# markdown 3.10
```

### 4. 데이터베이스 마이그레이션 (이미 완료됨)
```bash
python manage.py migrate
```

### 5. 관리자 계정 생성
```bash
python manage.py createsuperuser
```

### 6. 서버 실행
```bash
python manage.py runserver
```

### 7. 접속
- **메인**: http://127.0.0.1:8000/
- **관리자**: http://127.0.0.1:8000/admin/

---

## 사용 예시

### 문서 작성 예제

#### 마크다운 문법
```markdown
# Django 시작하기

Django는 **파이썬 웹 프레임워크**입니다.

## 설치

\`\`\`bash
pip install django
\`\`\`

## 특징

- MTV 패턴
- ORM 지원
- 관리자 페이지 자동 생성

## 참고 링크

[Django 공식 문서](https://docs.djangoproject.com/)

| 기능 | 설명 |
|------|------|
| ORM | 데이터베이스 추상화 |
| Admin | 관리자 인터페이스 |
```

---

## 향후 개선 사항

### 기능 추가
- [ ] 리비전 비교 (Diff)
- [ ] 최근 변경 문서 페이지
- [ ] 문서 즐겨찾기
- [ ] 이미지 업로드
- [ ] 사용자 알림 시스템
- [ ] 문서 이동/병합
- [ ] 토론 투표 기능

### 성능 최적화
- [ ] Redis 캐싱
- [ ] PostgreSQL Full Text Search
- [ ] CDN 연동
- [ ] 이미지 최적화

### UI/UX 개선
- [ ] 다크 모드
- [ ] 모바일 앱
- [ ] 실시간 편집 미리보기
- [ ] 위키 문법 에디터

---

## 라이선스
MIT License

## 개발자
Django Wiki Project Team

## 버전
1.0.0 (2025-11-28)
