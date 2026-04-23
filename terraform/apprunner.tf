resource "aws_apprunner_service" "backend" {
  service_name = "${var.project_name}-backend"

  source_configuration {
    auto_deployments_enabled = false

    authentication_configuration {
      access_role_arn = aws_iam_role.apprunner_ecr.arn
    }

    image_repository {
      image_identifier      = "${aws_ecr_repository.backend.repository_url}:latest"
      image_repository_type = "ECR"

      image_configuration {
        port = "8000"
        runtime_environment_variables = {
          USE_BEDROCK      = var.use_bedrock
          OPENROUTER_MODEL = var.openrouter_model
          AWS_REGION       = var.aws_region
          SQS_QUEUE_URL    = aws_sqs_queue.agent_bus.id
          DATABASE_URL     = "postgresql://${var.db_username}:${var.db_password}@${aws_rds_cluster.aurora.endpoint}:5432/moneypal"
          FRONTEND_ORIGIN  = var.frontend_origin
        }
        runtime_environment_secrets = {
          OPENROUTER_API_KEY = aws_secretsmanager_secret.openrouter.arn
        }
      }
    }
  }

  instance_configuration {
    cpu               = "1024"
    memory            = "2048"
    instance_role_arn = aws_iam_role.apprunner_task.arn
  }

  health_check_configuration {
    protocol = "HTTP"
    path     = "/health"
    interval = 10
    timeout  = 5
  }

  depends_on = [
    aws_iam_role_policy_attachment.apprunner_ecr_access,
    aws_iam_role_policy.task_inline,
  ]
}
