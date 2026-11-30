import pytest

from pages.courses.courses_list_page import CoursesListPage
from pages.courses.create_course_page import CreateCoursePage


@pytest.mark.courses
@pytest.mark.regression
class TestCourses:
    def test_empty_courses_list(self, courses_list_page: CoursesListPage) -> None:
        courses_list_page.visit(
            "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses"
        )
        courses_list_page.navbar.check_visible("username")
        courses_list_page.sidebar.check_visible()
        courses_list_page.toolbar_view.check_visible()
        courses_list_page.check_visible_empty_view()

    def test_create_course(
        self, create_course_page: CreateCoursePage, courses_list_page: CoursesListPage
    ) -> None:
        create_course_page.visit(
            "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses/create"
        )
        create_course_page.create_course_toolbar.check_visible()
        create_course_page.create_course_form.check_visible(
            title="", estimated_time="", description="", max_score="0", min_score="0"
        )
        create_course_page.image_upload_widget.check_visible(is_image_uploaded=False)
        create_course_page.create_course_exercises_toolbar.check_visible()
        create_course_page.create_course_exercises_toolbar.check_visible_create_exercise_button()
        create_course_page.check_visible_exercises_empty_view()
        create_course_page.image_upload_widget.upload_preview_image(
            file="./testdata/files/image.png"
        )
        create_course_page.image_upload_widget.check_visible(is_image_uploaded=True)

        title = description = "Playwright"
        estimated_time = "2 weeks"
        max_score = "100"
        min_score = "10"

        create_course_page.create_course_form.fill(
            title=title,
            estimated_time=estimated_time,
            description=description,
            max_score=max_score,
            min_score=min_score,
        )
        create_course_page.create_course_toolbar.click_create_course_button()

        courses_list_page.toolbar_view.check_visible()
        courses_list_page.course_view.check_visible(
            title=title,
            estimated_time_text=estimated_time,
            max_score_text=max_score,
            min_score_text=min_score,
            index=0,
        )
