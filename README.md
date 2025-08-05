```
pip install uv
```

설치 후 root에서

```
pnpm project:setp
```

실행 후 db로컬 또는 remote 여부, project이름, description, backend url, openai api key 세팅

backend url은 local은 default

```
cd apps/backend
uv sync // pnpm install이랑 같은 기능
uv lock
uv run alembic upgrade head //로컬 db로 정의해둔 models migration
```
