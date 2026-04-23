variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "project_name" {
  type    = string
  default = "moneypal"
}

variable "environment" {
  type    = string
  default = "prod"
}

variable "openrouter_api_key" {
  type        = string
  description = "OpenRouter API key (stored in Secrets Manager)"
  sensitive   = true
}

variable "use_bedrock" {
  type    = string
  default = "false"
}

variable "openrouter_model" {
  type    = string
  default = "anthropic/claude-3.5-sonnet"
}

variable "db_username" {
  type    = string
  default = "moneypal_admin"
}

variable "db_password" {
  type      = string
  sensitive = true
}

variable "frontend_origin" {
  type        = string
  description = "Allowed CORS origin for the frontend (CloudFront URL once known)"
  default     = "*"
}
