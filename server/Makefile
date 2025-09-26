APP_PORT ?= 8080

up:
	uvicorn app.main:app --host 0.0.0.0 --port $(APP_PORT) --reload

down:
	-@kill $$(lsof -t -i :$(APP_PORT))