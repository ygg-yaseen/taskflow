from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from .models import Project, Task
from django.contrib import messages
from django import forms
from .models import Task

class RoleMixin(UserPassesTestMixin):
    def test_func(self):
        return True # Default to True, overridden in subclasses

class ManagerRequiredMixin(RoleMixin):
    def test_func(self):
        user = self.request.user
        return user.is_superuser or user.groups.filter(name='Manager').exists()

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'core/dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        if user.is_superuser or user.groups.filter(name='Manager').exists():
            context['projects'] = Project.objects.all()
            context['tasks'] = Task.objects.all()
        else:
            context['projects'] = Project.objects.filter(tasks__assignee=user).distinct()
            context['tasks'] = Task.objects.filter(assignee=user)
        return context

# Project Views (Manager/Admin Only)
class ProjectListView(LoginRequiredMixin, ManagerRequiredMixin, ListView):
    model = Project
    template_name = 'core/project_list.html'
    context_object_name = 'projects'

class ProjectDetailView(LoginRequiredMixin, DetailView):
    model = Project
    template_name = 'core/project_detail.html'
    context_object_name = 'project'

class ProjectCreateView(LoginRequiredMixin, ManagerRequiredMixin, CreateView):
    model = Project
    template_name = 'core/project_form.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('project_list')

    def form_valid(self, form):
        form.instance.manager = self.request.user
        messages.success(self.request, "Project created successfully.")
        return super().form_valid(form)

class ProjectUpdateView(LoginRequiredMixin, ManagerRequiredMixin, UpdateView):
    model = Project
    template_name = 'core/project_form.html'
    fields = ['name', 'description', 'manager']
    success_url = reverse_lazy('project_list')

    def form_valid(self, form):
        messages.success(self.request, "Project updated successfully.")
        return super().form_valid(form)

class ProjectDeleteView(LoginRequiredMixin, ManagerRequiredMixin, DeleteView):
    model = Project
    template_name = 'core/project_confirm_delete.html'
    success_url = reverse_lazy('project_list')
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Project deleted successfully.")
        return super().delete(request, *args, **kwargs)

# Task Views
class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = 'core/task_list.html'
    context_object_name = 'tasks'

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser or user.groups.filter(name='Manager').exists():
            return Task.objects.all()
        return Task.objects.filter(assignee=user)

class TaskDetailView(LoginRequiredMixin, DetailView):
    model = Task
    template_name = 'core/task_detail.html'
    context_object_name = 'task'

class TaskCreateView(LoginRequiredMixin, ManagerRequiredMixin, CreateView):
    model = Task
    template_name = 'core/task_form.html'
    fields = ['title', 'description', 'project', 'assignee', 'status']
    success_url = reverse_lazy('task_list')

    def form_valid(self, form):
        messages.success(self.request, "Task created successfully.")
        return super().form_valid(form)

class EmployeeTaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['status']

class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    template_name = 'core/task_form.html'
    success_url = reverse_lazy('task_list')

    def get_form_class(self):
        user = self.request.user
        if user.is_superuser or user.groups.filter(name='Manager').exists():
            return super().get_form_class() # Default ModelForm with all fields
        return EmployeeTaskForm # Only status field for Employees

    def get_fields(self):
        user = self.request.user
        if user.is_superuser or user.groups.filter(name='Manager').exists():
            return ['title', 'description', 'project', 'assignee', 'status']
        return None # Used get_form_class instead

    def get_queryset(self):
        user = self.request.user
        qs = super().get_queryset()
        if user.is_superuser or user.groups.filter(name='Manager').exists():
            return qs
        return qs.filter(assignee=user)

    def form_valid(self, form):
        messages.success(self.request, "Task updated successfully.")
        return super().form_valid(form)

class TaskDeleteView(LoginRequiredMixin, ManagerRequiredMixin, DeleteView):
    model = Task
    template_name = 'core/task_confirm_delete.html'
    success_url = reverse_lazy('task_list')
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "Task deleted successfully.")
        return super().delete(request, *args, **kwargs)
