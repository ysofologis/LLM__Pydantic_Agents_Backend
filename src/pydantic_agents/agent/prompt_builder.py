"""
Prompt Builder for Pydantic AI Agents.
"""

from typing import Any, Callable, Optional
from string import Template
from pydantic import BaseModel


class PromptTemplate(BaseModel):
    """
    A template for building prompts with variable substitution.

    Attributes:
        template: The prompt template string with {variables}
        variables: List of required variable names
    """

    template: str
    variables: list[str] = []

    def render(self, **kwargs: Any) -> str:
        """
        Render the template with provided values.

        Args:
            kwargs: Variable values to substitute

        Returns:
            Rendered prompt string
        """
        return Template(self.template).substitute(**kwargs)

    def format(self, **kwargs: Any) -> str:
        """
        Format the template with provided values.

        Alternative to render()using str.format()

        Args:
            kwargs: Variable values to substitute

        Returns:
            Formatted prompt string
        """
        return self.template.format(**kwargs)


class RolePrompt(BaseModel):
    """
    A prompt for a specific role.

    Attributes:
        role: The role name (e.g., 'assistant', 'analyst', 'coder')
        system_prompt: The system prompt for this role
    """

    role: str
    system_prompt: str


class PromptBuilder(BaseModel):
    """
    Builds dynamic prompts with role-based templates.

    Provides:
    - Variable interpolation
    - Role-based prompt templates
    - Dynamic prompt composition
    """

    templates: dict[str, str] = {}
    roles: dict[str, RolePrompt] = {}

    def add_template(self, name: str, template: str) -> None:
        """
        Add a prompt template.

        Args:
            name: Template name
            template: Template string with {variables}
        """
        self.templates[name] = template

    def add_role(self, role: str, system_prompt: str) -> None:
        """
        Add a role-based prompt.

        Args:
            role: Role name
            system_prompt: System prompt for this role
        """
        self.roles[role] = RolePrompt(role=role, system_prompt=system_prompt)

    def build_prompt(
        self,
        template_name: str,
        role: Optional[str] = None,
        **kwargs: Any,
    ) -> str:
        """
        Build a prompt from template and role.

        Args:
            template_name: Name of the template to use
            role: Optional role name to prepend
            kwargs: Variables for template substitution

        Returns:
            Built prompt string
        """
        # Start with role prompt if specified
        prompt_parts = []

        if role and role in self.roles:
            prompt_parts.append(self.roles[role].system_prompt)

        # Add main template
        if template_name in self.templates:
            prompt_parts.append(self.templates[template_name].format(**kwargs))

        return "\n\n".join(prompt_parts)

    def get_role_prompt(self, role: str) -> Optional[str]:
        """
        Get the system prompt for a role.

        Args:
            role: Role name

        Returns:
            System prompt or None if role doesn't exist
        """
        if role in self.roles:
            return self.roles[role].system_prompt
        return None


def create_default_prompts() -> PromptBuilder:
    """
    Create a PromptBuilder with default role prompts.

    Returns:
        PromptBuilder with default templates and roles
    """
    builder = PromptBuilder()

    # Add default role prompts
    builder.add_role(
        "assistant",
        "You are a helpful, knowledgeable AI assistant. "
        "Provide clear, accurate, and concise answers.",
    )

    builder.add_role(
        "analyst",
        "You are a data analyst. Focus on providing insights, "
        "trends, and actionable recommendations based on data.",
    )

    builder.add_role(
        "coder",
        "You are a software development expert. Provide clean, "
        "efficient code with proper documentation and comments.",
    )

    builder.add_role(
        "critic",
        "You are a critical thinker. Analyze arguments, identify "
        "flaws, and provide constructive feedback.",
    )

    return builder
