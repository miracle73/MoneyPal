resource "aws_sqs_queue" "agent_bus" {
  name                       = "${var.project_name}-agent-bus"
  visibility_timeout_seconds = 60
  message_retention_seconds  = 86400
  delay_seconds              = 0
  receive_wait_time_seconds  = 0
}
