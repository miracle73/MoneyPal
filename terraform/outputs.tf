output "ecr_repository_url" {
  value = aws_ecr_repository.backend.repository_url
}

output "app_runner_service_arn" {
  value = aws_apprunner_service.backend.arn
}

output "app_runner_service_url" {
  value = aws_apprunner_service.backend.service_url
}

output "frontend_bucket_name" {
  value = aws_s3_bucket.frontend.bucket
}

output "cloudfront_distribution_id" {
  value = aws_cloudfront_distribution.frontend.id
}

output "cloudfront_domain_name" {
  value = aws_cloudfront_distribution.frontend.domain_name
}

output "aurora_cluster_endpoint" {
  value = aws_rds_cluster.aurora.endpoint
}

output "sqs_queue_url" {
  value = aws_sqs_queue.agent_bus.id
}

output "secret_arn" {
  value = aws_secretsmanager_secret.openrouter.arn
}
