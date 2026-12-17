import allure
import pytest
from allure_commons.types import Severity

from pages.courses.courses_list_page import CoursesListPage
from pages.courses.create_course_page import CreateCoursePage
from tools.allure.epics import AllureEpic
from tools.allure.features import AllureFeature
from tools.allure.stories import AllureStory
from tools.allure.tags import AllureTag


@pytest.mark.courses
@pytest.mark.regression
@allure.tag(AllureTag.REGRESSION, AllureTag.COURSES)
@allure.epic(AllureEpic.LMS)
@allure.feature(AllureFeature.COURSES)
@allure.story(AllureStory.COURSES)
@allure.parent_suite(AllureEpic.LMS)
@allure.suite(AllureFeature.COURSES)
@allure.sub_suite(AllureStory.COURSES)
class TestCourses:
    @allure.title("Check displaying of empty courses list")
    @allure.severity(Severity.NORMAL)
    def test_empty_courses_list(self, courses_list_page: CoursesListPage) -> None:
        courses_list_page.visit(
            "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses"
        )
        courses_list_page.navbar.check_visible("username")
        courses_list_page.sidebar.check_visible()
        courses_list_page.toolbar_view.check_visible()
        courses_list_page.check_visible_empty_view()

    @allure.title("Create course")
    @allure.severity(Severity.CRITICAL)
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

    @allure.title("Edit course")
    @allure.severity(Severity.CRITICAL)
    def test_edit_course(
        self, create_course_page: CreateCoursePage, courses_list_page: CoursesListPage
    ):
        create_course_page.visit(
            "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/courses/create"
        )
        create_course_page.image_upload_widget.upload_preview_image(
            file="./testdata/files/image.png"
        )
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
        courses_list_page.course_view.menu.click_edit(0)
        title2 = description2 = "Playwright2"
        estimated_time2 = "4 weeks"
        max_score2 = "1002"
        min_score2 = "102"
        create_course_page.create_course_form.fill(
            title=title2,
            estimated_time=estimated_time2,
            description=description2,
            max_score=max_score2,
            min_score=min_score2,
        )
        create_course_page.create_course_toolbar.click_create_course_button()
        courses_list_page.toolbar_view.check_visible()
        courses_list_page.course_view.check_visible(
            title=title2,
            estimated_time_text=estimated_time2,
            max_score_text=max_score2,
            min_score_text=min_score2,
            index=0,
        )
