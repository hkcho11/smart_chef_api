# Smart Chef API

스마트 셰프 API - 재료 관리 및 레시피 추천 서비스

## 프로젝트 소개

1. 이미 있는 재료 데이터 저장
2. 장보고 온 영수증 찍어서 올려서 재료 데이터 저장
3. 유통기한 가까운 순으로 우선 사용하고 재료 조합 후 레시피 추천

## 프로젝트 초기 세팅

### 1. 사전 요구사항

- Python 3.8 이상
- MongoDB (로컬 또는 클라우드)
- Git (선택사항)

### 2. 프로젝트 클론 또는 다운로드

```bash
# Git을 사용하는 경우
git clone <repository-url>
cd smart_chef_api

# 또는 프로젝트 폴더로 이동
cd smart_chef_api
```

### 3. 가상환경 생성 및 활성화

#### Windows (PowerShell)
```powershell
# 가상환경 생성
python -m venv venv

# 가상환경 활성화
.\venv\Scripts\Activate.ps1
```

#### Windows (Command Prompt)
```cmd
# 가상환경 생성
python -m venv venv

# 가상환경 활성화
venv\Scripts\activate.bat
```

#### macOS/Linux
```bash
# 가상환경 생성
python3 -m venv venv

# 가상환경 활성화
source venv/bin/activate
```

### 4. 의존성 설치

가상환경이 활성화된 상태에서 다음 명령어를 실행하세요:

```bash
pip install -r requirements.txt
```

### 5. 환경 변수 설정

프로젝트 루트 디렉토리에 `.env` 파일을 생성하고 다음 내용을 추가하세요:

```env
# MongoDB 연결 설정
MONGODB_URL=mongodb://localhost:27017

# CORS 허용 주소 (쉼표로 구분)
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

**MongoDB Atlas (클라우드) 사용 시:**
```env
MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

**프로덕션 환경:**
```env
MONGODB_URL=mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

> ⚠️ **주의**: 
> - `.env` 파일은 `.gitignore`에 포함되어 있어 Git에 커밋되지 않습니다. 실제 연결 정보를 입력하세요.
> - 환경 변수 이름은 `MONGODB_URL`입니다 (MONGODB_URI가 아님).
> - `.env` 파일이 없거나 환경 변수가 설정되지 않은 경우 기본값이 사용됩니다:
>   - `MONGODB_URL`: `mongodb://localhost:27017`
>   - `CORS_ORIGINS`: `http://localhost:3000,http://127.0.0.1:3000`
> - `CORS_ORIGINS`는 쉼표로 구분하여 여러 주소를 지정할 수 있습니다.

### 6. MongoDB 설정

#### 로컬 MongoDB 사용
1. MongoDB를 설치하고 실행합니다.
2. 기본 포트(27017)로 실행 중인지 확인합니다.

#### MongoDB Atlas 사용
1. [MongoDB Atlas](https://www.mongodb.com/cloud/atlas)에서 계정을 생성합니다.
2. 클러스터를 생성하고 연결 문자열을 복사합니다.
3. `.env` 파일의 `MONGODB_URI`에 연결 문자열을 입력합니다.

### 7. 서버 실행

#### 방법 1: Python으로 직접 실행
```bash
python main.py
```

#### 방법 2: uvicorn 명령어 사용
```bash
uvicorn main:app --reload
```

서버가 성공적으로 실행되면 다음 메시지가 표시됩니다:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### 8. API 문서 확인

서버 실행 후 다음 URL에서 API 문서를 확인할 수 있습니다:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **API 루트**: http://localhost:8000

## API 엔드포인트

### 재료 관리 (`/ingredients`)
- `GET /ingredients` - 모든 재료 조회
- `POST /ingredients` - 새 재료 추가

### 레시피 (`/api/recipe`)
- `GET /api/recipe/` - 레시피 목록 조회
- `GET /api/recipe/recommend` - 레시피 추천
- `GET /api/recipe/{recipe_id}` - 특정 레시피 조회

### 냉장고 관리 (`/api/fridge`)
- `GET /api/fridge/ingredients` - 재료 목록 조회
- `POST /api/fridge/ingredients` - 재료 추가
- 기타 재료 관리 API

## 프로젝트 구조

```
smart_chef_api/
├── main.py                 # FastAPI 앱 및 서버 실행
├── database/
│   └── database.py        # MongoDB 연결 설정
├── routers/               # API 라우터
│   ├── recipe.py         # 레시피 관련 API
│   └── ingredients.py     # 재료 관련 API
├── schemas/               # Pydantic 스키마
│   └── ingredients.py    # 재료 데이터 모델
├── requirements.txt       # Python 의존성
├── .env                   # 환경 변수 (생성 필요)
└── README.md             # 프로젝트 문서
```

## 문제 해결

### MongoDB 연결 오류
- MongoDB 서버가 실행 중인지 확인하세요.
- `.env` 파일의 `MONGODB_URI`가 올바른지 확인하세요.
- 방화벽 설정을 확인하세요.

### 패키지 설치 오류
- Python 버전이 3.8 이상인지 확인하세요.
- 가상환경이 활성화되어 있는지 확인하세요.
- `pip install --upgrade pip`로 pip를 업그레이드하세요.

### 포트 충돌
- 8000 포트가 이미 사용 중인 경우, `main.py`의 포트 번호를 변경하세요.
- 또는 uvicorn 실행 시 `--port` 옵션을 사용하세요:
  ```bash
  uvicorn main:app --reload --port 8001
  ```

## 개발 환경

- **Python**: 3.8+
- **FastAPI**: 0.119.1
- **MongoDB**: 4.0+
- **Motor**: 3.6.0 (비동기 MongoDB 드라이버)

## 라이선스

이 프로젝트는 개인 프로젝트입니다. 
