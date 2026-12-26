# Using square brackets
print(project_config["app_name"])  # Output: Capstone

# Using .get() (safer if a key might be missing)
print(project_config.get("version"))  # Output: 1.0

project_config = {"app_name": "Capstone", "version": "1.0"}
