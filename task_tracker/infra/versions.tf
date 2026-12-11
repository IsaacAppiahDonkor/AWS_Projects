terraform {
  required_version = "~> 1.9"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.60"
    }
  }
}

provider "aws" {
  region = var.region

  # Every resource gets these tags without you writing them each time.
  # The Group tag is what makes per-group cost reporting possible.
  default_tags {
    tags = {
      Group     = var.group_name
      Programme = "cloud-internship"
      ManagedBy = "terraform"
    }
  }
}

variable "image_tag" {
  description = "Which image tag in ECR to deploy"
  type        = string
  default     = "v1"
}

variable "container_port" {
  type    = number
  default = 8080
}

variable "db_password" {
  description = "Database password. Comes from terraform.tfvars, never from here."
  type        = string
  sensitive   = true
}

terraform {
  required_version = "~> 1.9"
 
  backend "s3" {
    bucket         = "group1a-task-tracker-031871827629"   # YOUR bucket
    key            = "infra/terraform.tfstate"
    region         = "eu-west-1"
    dynamodb_table = "group1a-tflock"                 # YOUR table
    encrypt        = true
  }
 
  #required_providers {
    #aws = { source = "hashicorp/aws", version = "~> 5.60" }
  #}
}
