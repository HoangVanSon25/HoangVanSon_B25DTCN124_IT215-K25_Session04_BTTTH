from fastapi import FastAPI, HTTPException

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]


@app.get("/courses")
def display_courses():
    if courses:
        return {
            "message": "Lấy danh sách khóa học thành công",
            "data": courses
        }
    raise HTTPException(
        status_code=404, detail="Không tìm thấy khóa học nào trong hệ thống")


@app.get("/courses/search")
def search_courses(
    mode: str | None = None,
    category: str | None = None
):
    result = courses
    if mode is not None:
        result = [coures for coures in courses if coures["mode"].lower(
        ).strip() == mode.lower().strip()]

    if category is not None:
        result = [
            coures for coures in courses if coures["category"].lower().strip() == category.lower().strip()]
    if result:
        return {
            "message": "Tìm thấy khóa học",
            "data": result
        }
    raise HTTPException(status_code=404, detail="Không tìm thấy khóa học")


@app.get("/courses/{course_id}")
def courses_detail(course_id: int):
    result = [coures for coures in courses if coures["id"] == course_id]
    if result:
        return {
            "message": "Tìm thấy khóa học",
            "data": result
        }
    raise HTTPException(status_code=404, detail="Không tìm thấy khóa học")
