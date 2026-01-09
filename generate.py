from utils import run_command


def generate_api(package_name: str, swagger_url: str, templates: str | None = None) -> None:
    command = ["java", "-jar", "openapi-generator-cli.jar", "generate", "-i", swagger_url, "-g", "python", "-o",
               package_name, "--library", "asyncio", "--package-name", f"{package_name}.{package_name}", "--skip-validate-spec"]
    if templates:
        command.extend(["-t", templates])
    run_command(command)


generate_api(
    package_name="common_service",
    swagger_url="http://185.185.143.231:5051/swagger/Common/swagger.json"
    #templates="C:/Git_projects/learning/openapi-generator/modules/openapi-generator/src/main/resources/python"
)
