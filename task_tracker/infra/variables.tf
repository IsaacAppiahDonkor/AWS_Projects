variable "region" {
  description = "AWS region. Everyone in the cohort uses the same one."
  type        = string

}

variable "group_name" {
  description = "Short group name, used as a prefix on every resource"
  type        = string

  # keep it short - some AWS names have a 32 character limit
}
