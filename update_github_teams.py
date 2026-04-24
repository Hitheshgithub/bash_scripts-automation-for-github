import subprocess

# Set variables
org = "tr"
repo = "205159-cp_tam"  # e.g. "200172-repo1"
admin_team = "Checkpoint-US-DevOps-Admin"
old_admin_team = "Checkpoint-US-DevOps"

# Step 1: Add new admin team as admin
add_admin_cmd = [
    "gh", "api",
    f"/orgs/{org}/teams/{admin_team}/repos/{org}/{repo}",
    "--method", "PUT",
    "-f", "permission=admin"
]
print("Adding admin team...")
subprocess.run(add_admin_cmd, check=True)

# Step 2: Update old admin team to maintainer
update_old_admin_cmd = [
    "gh", "api",
    f"/orgs/{org}/teams/{old_admin_team}/repos/{org}/{repo}",
    "--method", "PUT",
    "-f", "permission=maintain"
]
print("Updating old admin team to maintainer...")
subprocess.run(update_old_admin_cmd, check=True)

print("Done for repo:", repo)