# Workflow: Axis Robotics Task Monitor

## Goal
Monitor a robotics task hub for new active tasks and notify the user when tasks become available.

## Flow

1. A cron job runs every fixed interval.
2. The monitor checks session validity.
3. It fetches active task data.
4. It filters tasks that are live and not completed by the user.
5. It reports task IDs, task names, success rates, and slot usage.
6. If tasks require manual execution or fresh login, it asks for the required input.

## Agent value
The user does not need to repeatedly open the dashboard. The agent turns dashboard monitoring into a reliable notification system.
