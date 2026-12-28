---
type: Policy
title: "Airflow Standards & Best Practices"
description: "Knowledge extracted from Airflow Standards & Best Practices.docx."
tags: [policy, standard]
generated: { by: "cursor/composer", at: "2026-12-28T10:57:11Z" }
sources:
  - id: src-0b622e
    resource: "file://source-documents/Airflow Standards & Best Practices.docx"
    title: "Airflow Standards & Best Practices.docx"
---

This concept was extracted from the source Office document `Airflow Standards & Best Practices.docx` in `source-documents/`.[^src-0b622e]

# Content

Data Engineering & Analytical Engineering Airflow Standards & Best Practices

Spicy Mint Q2 2026 - Released on May 20, 2026

Last Updated May 15, 2026

# Overview

## What is Airflow?

Apache Airflow (or simply Airflow) is a platform for programmatically authoring, scheduling, and monitoring workflows. Use Airflow to author workflows as Directed Acyclic Graphs (DAGs) of tasks. The Airflow scheduler executes your tasks across an array of workers while following the specified dependencies.

Airflow works best with workflows that are mostly static and change infrequently. When the DAG structure is similar from one run to the next, it clarifies the unit of work and continuity. Airflow is commonly used to process data, but has the opinion that tasks should be idempotent (i.e., results of the task will be the same, and will not create unintended duplicated data in a destination system), and should not pass large quantities of data from one task to the next (though tasks can pass metadata using Airflow’s XCom feature).

Airflow is not a streaming solution, but it’s frequently used to handle real-time data by processing it in scheduled batches.

## References & disclaimers

By using/interacting with Airflow at Colgate, either through the UI or programmatically on GitHub, you certify that you have read, understood, and agree to all the standards and best practices outlined in this document. The data platform team reserves the right to revoke contributor/user access from any Airflow user found to repeatedly violate the rules and recommendations outlined in this document. Additionally, the Data Platform Team leads, Data Engineering Team leads, Devops Team leads, and Security Team leads reserve the right to disable and remove any DAGs that are found to be in violation of any internal Colgate policies, including but not limited to this Airflow Standards & Best Practices document.

This document is meant to work in conjunction with other standards documents published within Colgate, such as the DevSecOps policy. Any information that seems conflicting, ambiguous, or outdated should be brought to the attention of the Data Engineering Platforms Team for clarification via airflow_app_owners@colpal.com.

While there are many great public resources available for documentation on usage, standards, and best practices around Airflow & its constituent tools, the information compiled in this document shall supersede all publicly available documentation.

## Requesting support

Support for issues around Airflow as a platform is broken down into a 3 Tier structure:

In order to escalate support requests from Tier 1 to Tier 2, Tier 1 support teams can fill out the support form provided by the Data Platforms Solutions Architecture team.

If the issue requires escalation to Tier 3, the Solution Architecture team will handle the escalation - do not directly escalate support requests from Tier 1 to Tier 3. Support requests that do not abide by the outlined support structure will not be prioritized. The flow diagram below visually outlines the full support model:

Lastly, if there are any questions, concerns, and/or suggestions around the contents of this document, you may contact airflow_app_owners@colpal.com directly.

# Airflow Instance Guidelines & Best Practices

## Platform architecture

Colgate hosts multitenant Airflow instances on shared Kubernetes infrastructure, managed through Google’s Kubernetes Engine. The architecture team maintains two clusters within the cp-saa-prod-k8s-shared GCP project: the shared-staging cluster that hosts non-production namespaces, and the shared-production cluster that hosts production namespaces.

The available compute resources are not only shared within each cluster, but also capped with upper limits. This highlights why it is important to be mindful when writing, scheduling, and running DAGs in Airflow. Excessive resource reservations and requests can bottleneck the entire cluster, impacting other applications and processes running within the shared space.

## Namespace & instance creation

Before you can request an Airflow instance, you must first have a namespace provisioned on Kubernetes. Colgate’s DevOps team offers a central Infrastructure as Code (IaC) repository for managing Kubernetes namespaces. You can follow the instructions in the README to understand the requirements and process for requesting a new namespace. Keep in mind that the requested namespace(s) must be compliant with the DevOps team’s namespace standards.

All Airflow instances must be defined and deployed through Colgate’s central IaC repository for Airflow. You can follow the README in the IaC repository to understand the process of requesting an instance. Additionally, all non-sandbox GitHub projects that wish to use Airflow must be accompanied by a minimum of 2 environments: one production environment, and at least one non-production (development) environment.

## Role Based Access Control (RBAC)

All instance definitions must also be accompanied by a permissions YAML that explicitly defines Users (Google groups are not supported). Instance/repository owners are responsible for reviewing and maintaining the permissions YAML. To facilitate revoking access for individuals who have left the organization, the Data Engineering Platform team has built an automated workflow that removes deprovisioned users on a monthly scheduled basis.

By default, all internal Colgate employees have Viewer-level access to all Airflow instances. This allows non-developers to access the instances and check on DAG run metadata, such as status, duration, and schedule information. Admin-level access is not available for general use, as admin users have permissions to configure, alter, or delete roles, users, variables, and other critical system components.

If you need to grant or revoke access, you can follow the Airflow RBAC Guide.

## Receiving emails

The Airflow platform is able to send emails for alerts on DAG and/or task states and via the EmailOperator. Colgate’s Airflow infrastructure validates and filters all outgoing emails via colpal/Amazon-SES-Service in order to stay within Amazon SES bounce and compliance rates.

In order for you to receive emails properly from the Airflow platform, you must abide by the inbox requirements outlined in this document. If you are not receiving emails correctly from your pipeline(s), please verify that you meet all the outlined inbox requirements prior to requesting support.

## Using the instance UI

In order to access the UI, all users will need to authenticate via Google’s OAuth2 sign-in in:

Once you successfully authenticate, you should be able to see the home page of your Airflow instance. Airflow’s documentation on the UI should provide a quick overview of the features and visualization you can find in the Airflow UI.

In general, the top banner of your Airflow homepage should be free of DAG Import Errors - this indicates that at least one DAG file in the dagbag is broken and unparsable by Airflow.

The following subsections will outline Colgate specific rules & best practices around interacting with the Airflow UI.

### Using Airflow Variables from the UI

Airflow provides a general key/value store that is global to the instance. These variables should only be used for overall configuration that covers the entire instance.

Airflow Variables are not meant for storing & fetching data between tasks/operators. To pass data from one task/operator to another, XComs should be leveraged instead. Additionally, Airflow’s official documentation recommends keeping settings and configurations in the DAG files instead of Airflow Variables so that they can be versioned using source control. If you need to be able to manually trigger DAGs with varying runtime configurations, you should look to leverage Airflow Params - do not store runtime configurations in Airflow Variables.

To use Airflow Variables from a DAG, you can either import & call get on the Variable model, or utilize Jinja templating. However, the official Airflow docs strongly recommend against using Variable.get() as it produces a request every time a DAG file is parsed by the scheduler if caching is not enabled. Instead, utilize Jinja templating as recommended by the official docs:

foo = {{ var.value.foo }} # foo = bar

json_example = {{ var.json.<variable_name> }} # deserializing json object



It is strictly prohibited to programmatically alter Airflow Variables as they impact DAGs across the entire instance - DAGs shall only read existing key/value pairs set in Airflow Variables. The only Airflow Variable that should be present is the unique Airflow API password that is supplied to each instance.

In lieu of Airflow Variables, we have provided a central file called _variables.py at the root of the dags directory in each repository on GitHub. Abstracting the ability to create & manage variables from the UI allows developers to leverage the many benefits of GitHub - version control, change history & lineage, programmatic enforcement of rulesets, and most importantly, approvals & change management. Standards and best practices around utilizing the _variables.py file can be found later in this document under the DAG standards section.

### Using DAGs from the UI

There are many useful features and visualizations available for developers in the Airflow UI. The list below outlines housekeeping rules that help promote performance, reliability, and also optimized utilization of shared Kubernetes resources and cloud spending:

DAGs in all environments should be turned off unless they are producing outputs actively used for development, testing/validation, or production usage

This means that DAGs that are paused for development must be turned off

Once DAGs are deployed to production, copies in development environment(s) must be turned off unless new features or changes are being worked on and tested

Running the same exact DAG without new features or changes in both the development and production environments wastes shared Kubernetes resources and cloud spending, while also bottlenecking other processes running in the same cluster or namespace

DAGs should not produce repeated failed scheduled runs in any environment

DAGs found to produce excessive repeated failed runs during audits will be subject to disabling by either the Platform Team or Architecture Team, regardless of their status as production pipelines

If a DAG is no longer needed, it should not be removed using the GUI

DAG deletion must occur through the respective GitHub repository - deletions from the GUI will not remove the DAG source code from the dagbag and will cause the DAG to reappear

DAGs should only be disabled and enabled by owners or developers who either own the pipelines or are actively working on them

Do not disable or enable DAGs that you are not familiar with

### Using Datasets from the UI

The navigation bar at the top of the instance hosts a view dedicated solely to Airflow Datasets. The Datasets View hosts a combined listing of all the available datasets and a graph illustrating how they are produced and consumed by DAGs. Selecting a dataset in either the list or the graph will not only highlight it and its relationships, but also provide its history of triggers (the DAG, task, time that it was triggered, and how many other DAGs it triggered).

Details on what Airflow Datasets are useful for are outlined in the latter Event-based scheduling using Airflow Datasets subsection of this document.

## DAG Disabler

To optimize resource consumption and reduce overall compute costs, the Data Engineering Platform Team will programmatically turn off DAGs in non-production environments on a periodic basis. This practice will help keep environments clean, improve performance, and address aforementioned cases where non-production DAGs are left running unnecessarily after promotion to production. Further details on the automation can be found in the Airflow DAG Disabler document, which is linked in the banner of every non-production Airflow instance.

## Image Mapper

The Data Engineering Platforms team has developed a custom plugin to streamline testing changes for frequently used containers. This plugin allows container images to be “remapped” for all KubernetesPodOperators in a given instance, introducing the ability to simulate promoting container changes to deployment branches. Consequently, developers can perform backwards-compatibility tests across an entire Airflow instance without manually updating dozens of DAGs.

The plugin is configured within the instance definition (values.yaml):

colpal:

chartVersion: "1.8.0-2.7.3"

config:

colpal:

image_mapper:

'{

"image_mappings": [

{

"pattern": "us-east4-docker.pkg.dev/example-registry/example:prd$",

"replacement": "us-east4-docker.pkg.dev/example-registry/example:123",

"description": "Map example:prd to example:123"

}

]

}'



This custom plugin will primarily be used for testing proposed container changes in the airflow-containers repository before they are merged into the master branch and released as the latest :prd tag image. The Data Engineering Platforms team will proactively reach out to impacted instances for consent and alignment before the custom plugin is leveraged for testing. Additionally, individual teams may request to use the plugin by submitting a PR to enable remapping in their own values.yaml.

# Airflow DAG Guidelines & Best Practices

## Local development

DAG development (and code development in general) should be performed on an IDE (we recommend using VS Code). Developers must clone their code through Git to sync their IDE with GitHub’s repositories. Developers must leverage a linting tool when writing code in their IDE - for Python in VS Code, we strongly recommend Ruff. Code pushed to any core landscape should be fully compilable and parsable, meaning a certain degree of local testing should be done prior to a pull request even being opened on GitHub.

## DAG standards

The following subsections will outline internal coding related standards and best practices for writing DAGs.

### Fundamentals for performance, reliability, & support

As mentioned in the Overview section, tasks in DAGs should be idempotent (results of the task will be the same, and will not create duplicated data in a destination system), and should not pass large quantities of data from one task to the next (though tasks can pass metadata using Airflow’s XCom feature).

For DAGs in production, the following must be in place to improve performance, reliability, & support:

Proper utilization of the following in default_args:

email_on_failure & email configured

A minimum of 3 and a maximum of 10 retries configured with an appropriate retry_delay duration

retry_exponential_backoff is not required, but leverage it if it makes sense for your DAG

Excessive retry counts are not recommended - if your DAG relies on dozens of retries to successfully complete a single run, the DAG and/or container itself must be optimized

You can find an example of default_args usage in this Airflow sample pipeline

In-code DAG documentation

If documentation for the DAG exists elsewhere (file in gdrive, README in GitHub, etc.), feel free to simply provide a link in dag.doc_md

Although task level documentation is not required, we strongly encourage its usage, especially for complex/custom tasks

Appropriate configuration of dagrun_timeout and/or execution_timeout

Based on the average/maximum expected runtime of your DAG, an appropriate dagrun_timeout should be set so that the DAG does not get stuck in extended/indefinite runs

If you’d like to control the expected runtime at a task level, you can set the execution_timeout on a task

The Platform Team recommends the two options above over setting an SLA for the task as the SLA notification only triggers on task completion - for cases where tasks can get stuck in extended/indefinite runs, you may not be notified in a promptly manner

Appropriate configuration of max_active_runs, max_active_tasks, and/or concurrency

max_active_runs limits the maximum number of active DAG runs allowed for a single given DAG, preventing the scheduler from creating new active DAG runs when the limit is exceeded - if this value is not defined, the environment level setting max_active_runs_per_dag of 32 is assumed

max_active_tasks limits the total number of tasks that can run at the same time for a single given DAG run - if this value is not defined, the environment level setting max_active_task_runs_per_dag of 32 is assumed

concurrency limits the total number of task instances allowed to run concurrently across all active DAG runs for a given DAG - if this value is not defined, environment level setting max_active_task_runs_per_dag of 32 is assumed

It is recommended to override the environment level defaults with lower values whenever possible, especially in cases where you do not need multiple concurrent runs of the DAG, do not need high levels of task parallelism (like for linear DAGs), and/or the DAG is hitting an external system such as an API or a database that might cause performance issues if hit too frequently

This not only improves performance for the specific DAG, but also may improve the performance of other DAGs running within the same environment

DAGs that are missing any of the above should not be promoted to the production landscape. Although DAGs in the develop landscape are works in progress, they should seek to implement the items above as soon as possible.

### Ruff Linting

Linting provides a set of rules for code that can help keep formatting consistent, catch common mistakes, and even warn against general security issues. The Ruff linter combines many rules from other well known linters (e.g., Flake8, isort, Black) and adds custom rules (e.g., Airflow, Numpy, Ruff) while providing extremely fast performance. As such it is also used as a requirement step during merges for DAGs. The current set of rules can be found in the colpal/airflow IaC repository in either the README.dagrules.md file or the actual toml file that is used by the dagbag-scanner action.

To use the rules, copy the configuration block into a pyproject.toml file at the root of your project directory. It is recommended to install Ruff for your IDE or command line editor.

In VSCode most Ruff commands are part of the Command Palette (Ctrl/Cmd + Shift + P) under >Ruff with >Ruff: Format imports, >Ruff: Format document, and >Ruff: Fix all auto-fixable problems being the most commonly used. These commands will help resolve a majority of simple issues.

### _variables.py file

As stated earlier in this document, abstracting the ability to create & manage variables from the UI allows developers to leverage the many benefits of GitHub - version control, change history & lineage, programmatic enforcement of rulesets, and most importantly, approvals & change management. At the root of the dags directory in the repository, you will find a file named _variables.py that looks like this:

import os

from dataclasses import dataclass

from functools import lru_cache

# This block defines the variables you will use in the DAGs

vars_by_env = {

"dev": {

"sf_database": "sf-database-dev",

"example_variable": "some_dev_value",

"another_example": 100,

},

"prd": {

"sf_database": "sf-database-prd",

"example_variable": "some_prod_value",

"another_example": 200,

},

}

# This block defines the variable type

@dataclass(frozen=True)

class _Variables:

namespace: str

env: str

sf_database: str

example_variable: str

another_example: int

@lru_cache(1)

def get_config() -> _Variables:

namespace_file = Path("/var/run/secrets/kubernetes.io/serviceaccount/namespace")

namespace = "dev"

if namespace_file.is_file():

namespace = namespace_file.read_text().strip()

if namespace == "github-actions":

namespace = os.environ.get("NAMESPACE", "dev")

env = namespace.split("-")[0]

# All landscapes are needed to be set to keep landscapes in sync for the congruency check

for landscape, values in vars_by_env.items():

values["env"] = landscape

values["namespace"] = namespace

return _Variables(**vars_by_env[env])

Variables = get_config()



To add a new variable, you can can simply add a new key/value pair to both vars_by_env[“dev”] and vars_by_env[“prd”] - note that you must add congruent keys to both landscapes, otherwise an automated required check will block you from merging your changes in. Additionally, you must specify the variable value’s datatype in the _Variables class - failure to define the datatype or specifying the incorrect datatype will also fail the automated required check.

Note that this file is meant for global variables used across all DAGs in a given instance. It is not meant for variables used by a single DAG, or a small group of DAGs. Do not store DAG configurations or project-specific variables within the _variables.py file.

To use this file in your DAG, simply import Variables from the file:

from airflow.models.dag import DAG

from _variables import Variables # this imports the _variables.py values

NAMESPACE = Variables.namespace

ENV = Variables.env

EXAMPLE_VARIABLE = Variables.example_variable



### Operators

An operator is conceptually a template for a predefined task that you can just define declaratively inside your DAG. While Airflow has a very extensive set of operators available, the majority of DAGs should look to leverage the KubernetesPodOperator (KPO). This operator allows the developer to call a customized container image, pass input parameters to the container to direct the container’s behavior, and run the container image in a dedicated Kubernetes pod. You can find an example of KPO usage as well as recommended inputs to the operator below:

from _variables import Variables

from airflow.models.dag import DAG

from airflow.providers.cncf.kubernetes.operators.pod import KubernetesPodOperator

dag = DAG(

... # DAG definition

)

# static variables

container_registry = "us-east4-docker.pkg.dev/cp-artifact-registry"

container_uri = f"{container_registry}/airflow-containers/example"

namespace = Variables.namespace

annotations = {...} # this is where your Vault annotations would go

example_task = KubernetesPodOperator(

name="example_task", # name of the pod in which the task will run

task_id="example_task", # unique identifier for the task

image=f"{container_uri}:prd", # don't forget to set the correct image tag!

image_pull_policy="Always", # you should always pull the image

namespace=namespace, # the k8s namespace that hosts your Airflow instance

arguments=[

... # arguments of the container entrypoint

],

annotations=annotations, # pass in Vault annotations

service_account_name="vault-sidecar", # reference the Vault sidecar SA

dag=dag # pass in your dag you instantiate

)

# Helpful Tips:

# 1) try to keep the 'task_id' and 'name' congruent - it makes debugging in Kubernetes
#    logs much easier!

# 2) the default behavior of KPO is to delete the pod once execution is complete or
#    interrupted - change 'on_finish_action' to modify this behavior if you need the pod
#    to persist!

# 3) set 'do_xcom_push' to True if you need to use XComs

# 4) check the official Airflow docs on KPO to see the full list of input parameters and
#    what they do

Below is a table of popular Operators, their functions, and the Platform team’s level of recommendation for each Operator:

Note that this does not cover all Operators - if you would like feedback on a DAG design that leverages operators that are not strongly recommended, or operators not mentioned in the table above, please contact the Data Platforms team.

### Containers for Airflow tasks

While you may need a custom container to perform your engineering tasks within your DAG, you should first assess the inventory of containers that are available to avoid duplicating work and recreating something that already exists. Containers that are niche to a particular pipeline, domain, or process should be hosted in its respective repository. However, the Data Platforms team hosts the airflow-containers GitHub repository that houses a number of generic containers that are highly configurable & reusable. It is strongly recommended to use containers from this central repository over writing and hosting unique containers in domain analytics repositories whenever possible. If a container from airflow-containers meets the majority of your requirements but is missing small features, you may propose updates to the existing container by following the instructions in the repository’s root README.md file.

All containers that are written for any Airflow DAG should follow the Data Engineering Platform Team’s standards & best practices around containers (document coming soon!). Containers referenced in DAGs within a particular domain analytics repository should only reference containers built either from its respective repository or the central airflow-containers repository. DAGs must not reference containers from other engineering/analytics repositories.

### Using Vault through annotations

Colgate’s DevSecOps policy mandates that secrets must be contained and managed within an approved Colgate secret management tool. For Airflow DAGs, secrets such as service accounts or credentials must be stored in Vault and retrieved only during task runs.

Vault secrets are injected into Airflow tasks via a Vault Agent Injector. To keep the focus on usability within Airflow, the technical details of the Vault Agent injector will be skipped, but we encourage developers to check out the hyperlink to better understand how it works.

From the DAG code perspective, there are two main components to consider when fetching secrets from Vault: referencing the vault-sidecar Service Account inside the KubernetesPodOperator, and passing in correctly formatted annotations to the KubernetesPodOperator. Let’s take a look at an example block of code below:

from _variables import Variables

from airflow.models.dag import DAG

from airflow.providers.cncf.kubernetes.operators.pod import KubernetesPodOperator

namespace = Variables.namespace

env = Variables.env

project_id = Variables.gcp_project

annotations = {

# The three lines below are required for the Vault Agent container to function:

"vault.hashicorp.com/agent-inject": "true",

"vault.hashicorp.com/agent-pre-populate-only": "true",

"vault.hashicorp.com/role": namespace,

# The lines below are just examples of secret(s) retrieval

# Modify them to fit your needs / use-case

# A basic JSON secret. Data gets converted to JSON

"vault.hashicorp.com/agent-inject-template-<some_name>.json": (

"""{{ with secret "secret/<path_to_secret>" }}

{{ .Data | toJSON }}

{{ end }}"""

),

# A very common GCP credentials secret that requires base64 decoding on the key

"vault.hashicorp.com/agent-inject-template-gcp-sa-storage.json": (

f"""{{{{ with secret "secret/gcp-service-accounts/{project_id}/gcp-sa-storage" }}}}

{{{{ .Data.data.key | base64Decode }}}}

{{{{ end }}}}"""

),

# Notice: In f-strings, double curly braces are used to escape the f string, {{ }} -> { }

# https://docs.python.org/3/library/string.html#formatstrings
}

# You can view the full list of available annotations for the injector using the link below:

# https://developer.hashicorp.com/vault/docs/deploy/kubernetes/injector/annotations

example_task = KubernetesPodOperator(

name="example_task",

task_id="example_task",

...

annotations=annotations, # Pass in Vault annotations

service_account_name="vault-sidecar", # Reference the Vault sidecar SA

)

While the annotations may look intimidating, it is simply a dictionary that holds key/value pairs. Let’s first take a look at the required lines:

"vault.hashicorp.com/agent-inject" configures whether injection is explicitly enabled or disabled for a pod

To allow secret injection, this key must be set to ”true”

"vault.hashicorp.com/agent-pre-populate-only" configures whether an init container is the only injected container - if true, no sidecar container will be injected at runtime of the pod

Setting this key to ”true” is recommended to ensure clean pod termination

"vault.hashicorp.com/role" configures the Vault role used by the Vault Agent auto-auth method

The appropriate Vault role to use is simply the namespace name

It is strongly recommended to leverage the globally available namespace variable rather than explicitly defining the namespace as a new string

The required lines above ensure that the Vault Agent container is configured to authenticate and inject secrets correctly. From there, instructions on where to find the secret in Vault, and how to render the secret need to be provided in the annotations:

"vault.hashicorp.com/agent-inject-template-*" configures the template Vault Agent should use for rendering a secret

Set any unique string as part of the key in place of the wildcard

The value for this key is a templating language used by Vault Agent templating

The Vault Agent templates require the usage of the secret function

You can find full documentation on the templating language, including all available functions in this README file

Finally, as you can see in the KubernetesPodOperator() definition, the previously built annotations must be passed into the annotations parameter, and the ”vault-sidecar” service account name must be passed into the service_account_name parameter.

### DAG runs with config

For Airflow versions 2.7 and higher, the trigger UI form is skipped in the web UI if no parameters are defined in a DAG. In order to trigger your DAG with a web UI JSON entry, you must add  params to your DAG.

In general, it is best to avoid designing DAGs to require extensive runtime configurations - storing DAG configurations as code through GitHub allows for auditability, reproducibility, consistency in DAG run outputs, governance through change control processes, and limits potentials for code injections from potential malicious actors.

### XComs

XComs (short for “cross-communications”), allow tasks to communicate information to each other. XComs are meant for communicating small messages that downstream tasks may need, such as task metadata (like number of files processed, whether files contained data, etc.). XComs are not meant for passing entire datasets (such as dataframes) from one task to another. Additionally, XComs are not meant for storing or passing authentication parameters such as passwords or tokens.

### Custom resource requests / limits

By default, containers that run in Airflow instances on Colgate’s shared Kubernetes cluster get the following CPU & memory allocations:

If you are unfamiliar with the resource units, you can refer to this guide on resource units in Kubernetes.

Most containers written for data engineering tasks are written using Python 3. Python's native Global Interpreter Lock (GIL) only allows for one thread to execute at a time, even in a multi-threaded architecture with more than one CPU core. For this reason, unless you leverage an alternative interpreter or intimately understand how to leverage multi-threading, you will most likely never need more than 1 CPU in your request.

You may find that your container task in Airflow ran out of memory while running. Before you request more memory for your task, make sure you have done the following:

You checked if the task can be done outside of memory

You optimized your container code

If you have exceptions to the above, you may request custom resource configurations. However, you must provide the following requirements in your PR on GitHub:

Proof that you have exceptions to the above

For example, highlight the lines of code in your container that leverage multi-threading, or summarize your code optimization attempts

Screenshots from the GCP Metrics Explorer tool demonstrating that you are maxing out your current CPU/memory configurations

CPU Usage Time shows cumulative CPU usage on all cores used by the container in seconds

Memory Usage shows memory usage in bytes

You must include the filters namespace_name and dag_id to filter your DAG, but you can also view at the task level with the filter task_id

Other metrics such as CPU/Memory request utilization or CPU/Memory limit utilization (shown below) can help you get an understanding of whether you need to increase the request, the limit, or possibly both

Your pull request for custom resources will not be approved without the two requirements above.

For Airflow version 2.7.3, your custom resource request inside your DAG will look like this:

from airflow.providers.cncf.kubernetes.operators.pod import KubernetesPodOperator

from kubernetes.client import models as k8s

compute_resource = k8s.V1ResourceRequirements(

requests={"memory": "512Mi","cpu": "250m"},

limits={"memory": "4Gi", "cpu": "2000m"},

)

# Actual task definition with custom compute resources passed in

example_task = KubernetesPodOperator(

task_id="example_task",

name="example_task",

...

container_resources=compute_resource

)



By this point, you may have noticed that resource requests contain two parts: resource requests and resource limits. Make sure you understand how they both work before setting values. Understanding how requests and limits work in conjunction will not only help your DAG perform reliably, but also other DAGs on the same node.

### Naming & stylistic standards

Generally, DAG files written in Python should follow the PEP 8 style guide for Python:

Function and variable names should be lowercase, with words separated by underscores as necessary to improve readability

Constants should be written in all capital letters with underscores separating words

At a glance, DAG filenames should give some sense of what the file does. The details and intricacies of the DAG should be outlined in the DAG’s doc_md, but the filename should distinguish the file from other DAG files in the repository. Some good keywords to include in the filename would be the upstream data source or dataset being ingested (such as Amazon or Nielsen), technologies/services being leveraged (such as pubsub, api, or iceberg), or short functionality descriptors (such as backfill, full_table_load, or dag_builder). The dags/ directory standards outlined in a later section will cover how to structure the folders within the dags/ directory. If the directory structure already covers some of the previously recommended keywords to include, you do not need to be redundant in the filename. Ultimately, the directory structure and filename serve to improve organization, readability, and traceability of the DAG files.

In general, all names, whether they are functions, variables, constants, or file names, should be descriptive and unique. Avoid creating names such as temp_variable, function1, ingestion_dag_copy.py, pipeline_v2, etc.

### Metadata standards (owner and tags)

In the current state, the owner and tags parameters for DAGs serve as cosmetic labels for filtering DAGs from the UI. In the future, tags may be used by observability tools to filter and group DAGs. For now, it is recommended to add tags similarly to how one would construct a filename or create subdirectories.

The owner field for a DAG used to be leveraged for restricting access back in Airflow v1, but since the introduction of RBAC, the field has become nothing more than a cosmetic identifier. You may set the owner for a DAG as either the team that owns the development/maintenance of the DAG, or the domain the DAG is associated with. If you have a link that you would like to include, we recommend using owner_links in place of owner, which supports either an HTTP link or a mailto link. DO NOT set the owner as airflow as this is not helpful.

### Staging data in GCS for the raw Snowflake layer

The Data Warehousing Platform Team requires data to be staged in Google Cloud Storage prior to being pushed into the raw layer in Snowflake. The staged data files in GCS represent the “source of truth” for the data within the raw layer in Snowflake - if data is lost or unintentionally modified within Snowflake, the required staged GCS files serve as a recovery point for the lost/modified data within Snowflake. If the data is not staged prior to moving into the raw Snowflake layer, lost/modified data will not be recoverable.

The Data Platforms Team have centralized the ingestion GCP projects and well as the ingestion GCS buckets for use within Airflow:

cp-gcp-dev-ingestion hosts buckets for the dev Airflow instances

The source code for the GCP project and objects inside the project (including all the buckets and service accounts) can be found here

GCS buckets follow the naming convention dev-analytics-{domain key}-ingestion

cp-gcp-prod-ingestion hosts buckets fo the prd Airflow instances

The source code for the GCP project and objects inside the project (including all the buckets and service accounts) can be found here

GCS buckets follow the naming convention prd-analytics-{domain key}-ingestion

The buckets and service accounts for every instance will be pre-provisioned by the Data Platforms Team. Each Airflow instance must strictly use the pre-provisioned ingestion bucket and respective service account for staging data for the raw Snowflake layer - no other buckets should be utilized for this purpose. Additionally, the pre-provisioned staging bucket should solely be used for staging data - it should not serve other purposes, such as a drop-zone for source files for ingestion. For other GCS related use cases, you may set up integrations with other GCP projects.

A custom CP Storage Browser role is pre-granted to the full organization in both projects for all storage buckets. This custom role will allow users to list the buckets, managed folders, multipart uploads, and objects in GCS. For any elevated access requests, submit a FreshService request for an elevated role for individual(s) at a bucket level - do not request elevated role(s) at the project level. Elevated access requests should include a reasonable role and expiration timeframe. The Data Platforms team recommends CP Storage Reader for cases where you only need to download file(s) for troubleshooting, CP Storage Writer for cases where you need to download and delete file(s), and 7 days or less for role expiration. Requests for elevated access for the production project will require a Tier 2 support ticket to be submitted alongside the FreshService request.

### Event-based scheduling using Airflow Datasets

In addition to time-based scheduling, Airflow natively allows for DAGs to be scheduled based on events through Airflow Datasets. This built-in mechanism enables organization of data dependencies between decoupled DAGs, eliminating the need for external triggers.

Airflow Datasets implement the basic computer science “producer-consumer problem” by treating a dataset as a stand-in for a logical grouping of data. A producer task can mark a dataset as “updated” upon its success. All consumer DAGs that depend on the dataset will be triggered upon its update.

# Sample code taken from Airflow documentation on Datasets

from airflow.datasets import Dataset

with DAG(dag_id="producer", ...):

MyOperator(

# this task updates example.csv

outlets=[Dataset("s3://dataset-bucket/example.csv")],

...,

)

with DAG(

# this DAG will be scheduled when example.csv is updated by the DAG above

dag_id="consumer",

schedule=[Dataset("s3://dataset-bucket/example.csv")],

...,

):

...

When MyOperator from the “producer” DAG successfully runs, the “consumer” DAG will immediately be scheduled and run. This is useful for orchestrating multiple steps, such as an initial ingestion DAG purely for raw data and a subsequent transformation DAG for dbt model(s). Note that a dataset will only be marked as updated if the task completes successfully - if the task fails or if it is skipped, no update occurs, and consequently the consumer DAG will not be scheduled.

The Dataset class is defined by a Uniform Resource Identifier (URI). This URI is simply a string and has no meaning other than acting as an ID - it does not require or connect to any services or external links. Airflow recommends using the Dataset URI to indicate that a specific file, folder, or table in a particular location (s3, gs, snowflake, etc.) has been updated. It is important to note that URIs are case sensitive throughout, so take extra caution when defining and referencing URIs (ie. ”gs://example_dataset”, ”gs://Example_Dataset”, and ”GS://example_dataset” are all unique and considered different).

Only two restrictions exist on the dataset URI. Firstly, the URI must be valid, meaning it must be composed of only ASCII characters. Secondly, the URI scheme cannot be airflow, as this is reserved. Additionally, the identifier does not have to be an absolute URI - it can be a scheme-less, relative URI, or even just a simple path or string:

# Sample code taken from Airflow documentation on Datasets

from airflow.datasets import Dataset

# invalid datasets (Airflow will not import these, and a ValueError will be raised):

reserved = Dataset("airflow://example_dataset")

not_ascii = Dataset("èxample_datašet")

# valid datasets:

schemeless = Dataset("//example/dataset")

csv_file = Dataset("example_dataset")

# an extra dictionary can be included in a Dataset:

example_dataset = Dataset(

"s3://dataset/example.csv",

extra={"team": "trainees"},

)

Please note that Dataset URI and extra fields are not encrypted - they are stored as cleartext within Airflow’s metadata database. DO NOT store any sensitive values, especially credentials, in dataset URIs or extra key values!

The schedule parameter for a DAG can accept a list, thus DAGs can be constructed to require multiple datasets. This DAG will be scheduled once all datasets it consumes have been updated at least once since the last run - this means that if one dataset is updated multiple times before all consumed datasets have been updated, the downstream DAG will still only be run once. The illustration below visually represents how a consumer DAG with three dataset dependencies would be scheduled:

A DAG triggered by a dataset also provides additional templates and values relevant to the dataset that triggered the run. Information such as the producer DAG ID, start times (data interval start), and end times (data interval end) can be gathered from either Jinja templates or the decorator variables, allowing some flexibility and customization with the consumer DAG. Some scenarios where this may be useful are:

If a producer DAG uploads a file to some path that uses the run_id as identification, the consumer DAG can retrieve the run_id of the product DAG from the dataset event.

If a producer DAG is designed to be incremental, the consumer DAG can also be designed incrementally by fetching the increment / interval from the producer DAG.

If multiple DAGs act as producers, the consumer DAG can dynamically change its settings / configurations based on information from the producer DAG(s).

If a consumer DAG has multiple datasets, the consumer DAG can change settings / configurations (such as file paths or table names), based on the URI information from the datasets.

Finally, a listing of the relationship(s) between DAGs and datasets can be found in the Datasets panel of the UI. The Using Datasets from the UI subsection found earlier in this document outlines the Datasets View in more detail. You may notice that datasets allow Airflow users to organize DAGs in a way similar to how a DAG organizes its own tasks.

## GitHub repository & review standards

In order to push your DAG into an Airflow environment, it must be merged into a core branch in a GitHub repository via a pull request - typically, a develop branch for the development Airflow environment and a master or main branch for the production Airflow environment.

This section will cover the standards and best practices associated specifically with Airflow DAG changes on GitHub - if your pull request includes code changes outside of Airflow DAG files, you are still subject to any additional GitHub standards set by the Platform Teams for the respective technology that the code changes fall under. For example, if your pull request includes dbt model changes along with Airflow DAG changes, the dbt model changes will need to follow dbt standards and best practices. Additionally, standards set by the devops team for the entirety of the Colpal Org on GitHub shall apply in all cases.

### dags/ directory standards

In order for your DAG(s) to show up in Airflow UI, the DAG code must be placed within the dags/ directory of the respective repository that you are working in. At the root of the dags/ folder, you should find a markdown file that outlines the rules and structure of the directory:

In addition to the rules stated above, it is strongly recommended that ingestion DAGs be grouped into subfolders within dags/ingestion/, organized by some combination of subdomain, project, data source, etc. Ultimately, the domain/repository owner(s) should set whatever logical grouping would benefit the team of developers the most. These additional subfolders within dags/ingestion/ should include markdown documentation in the form of a README.md that outlines the logical grouping, the purpose of the DAGs, and any other detail that would be useful to someone navigating the repository.

### Pull request standards

Outside of the standards in place for DAG code/files described in earlier sections, the pull request itself has standards & requirements - below is a table that outlines the pull request requirements for a successful merge into either the development or production landscape:

If you are unfamiliar with any of the concepts mentioned in the table above, you may find more details in the following links:

GitHub docs on pull request reviews

GitHub docs on CODEOWNERs

GitHub docs on pull request checks

Pull requests that do not meet the minimum requirements & standards outlined above should not be approved and/or merged.

### Airflow related required checks

The Data Engineering Platforms team has built a GitHub action check to assist in the review process - this action programmatically checks some of the rules outlined the DAGs standards section, but it is not an all-encompassing check. If this check fails in your pull request, you most likely are in violation of at least one of the standards outlined; however, it is important to understand that this check passing does not guarantee that you have met all of the standards and best practices outlined in this document. It is important for reviewers to still do their due diligence and complete a thorough review.

The DAG validation action should be set as a required check in both landscapes, so if the action fails due to a violation of at least one set standard, the pull request will be blocked and be prevented from merging. For ease of usage, a summary message block will be created inside the pull request for any violations.

The Ruff Linting check will run all changed DAG files through the rulesets. Some rules such as syntax based ones are not required to pass the check and are marked as optional. Additionally, if the violated rules fall outside of the changed code, they will also be marked as optional. However, it is strongly recommended that developers fix them as they ensure consistent quality across all DAGs. This check has two core outputs:

A list of violations to the ruleset. At the top of the message is a count of the number of issues and how many of them are optional. These can be viewed in the Issues List dropdown organized by the files and lines of which the issues appear on. There is also a link to the respective Ruff site that explains the rule’s necessity and provides an example on how to fix it.

A diff for fixes. Some issues require manual fixing by the user and others have an automatic fix available. The latter can be applied by using a Ruff IDE extension or running ruff check --fix <file> in the command line. Alternatively for those without Ruff installed, a Quick Fixes Diff dropdown is available in the same PR message. Simply copy the diff into a file outside of the dags/ directory and run git diff apply <file>.

The dagbag check is a collection of an assortment of in-house rules to ensure configuration  quality. These rules include:

Preemptively checking for import errors, dags should load in Python without any errors

Enforcing Fundamentals for performance, reliability, & support such as with email, retry, and timeout configurations

Ensuring compliance with Custom resource requests / limits to prevent over allocation of costly resources

A full list of enforced dag rules is documented in README.dagrules.md, found in the root of the colpal/airflow IaC repository.

The _variables.py file check ensures that all variables can be accessed in both prd and dev landscapes and that the file has no basic Python errors. It does not check for breaking changes to dags or any changes to variables deemed important as that responsibility falls under the pull request reviewers.

### Responsibilities of pull request reviewers & mergers

As a reviewer of a pull request, your approval signifies that you have read through the full code changelog shown in the Files changed tab of the pull request, and that all changes proposed in the pull request not only meet the Airflow DAG standards outlined above, but also any additional standards that may apply to the technologies involved in the proposed changes. Though the author may include screenshots and links in the pull request to provide evidence of validation tests for their code, it is the responsibility of the reviewer to double check and verify that screenshots and links are valid. We strongly encourage the reviewer(s) to trigger the DAG(s) in the pull request themselves for additional validation. The reviewer should only leave an approval when they are confident that all files and changes proposed in the pull request meet all of Colgate’s internal standards, requirements, and best practices - otherwise, pull request comments or change requests should be leveraged.

Once a pull request has sufficient required approvals and required checks passing, it will be available to merge. If for some reason you would like to hold off on merging, you can always convert your pull request into a draft. Although a pull request may be available to merge, the merger should perform one last sanity check and ensure that the changes in the pull request meet all of the standards and best practices outlined. Ultimately, the pull request author, reviewers, and merger all share responsibility for the code being merged in.

# Changelog

## Spicy Mint

Spicy Mint is the moniker for the first iteration of major standards released by the Data Platforms team.

### 2026 Q2 Release [2026-05-20]

Added:

Receiving emails subsection

Changed:

Requesting support subsection’s diagram has been pivoted for easier viewing

Role Based Access Control (RBAC) subsection has been updated to include the Permissions Cleaner

Staging data in GCS for the raw Snowflake layer subsection has been updated to recommend roles and durations for elevated access requests

Pull request standards subsection now includes an additional requirement in both landscapes

Changelog subsections will now include direct links to the section(s) that have been changed

Removed:

n/a

### 2026 Q1 Release [2026-02-17]

Added:

DAG Disabler subsection

Image Mapper subsection

Using Datasets from the UI subsection

Event-based scheduling using Airflow Datasets subsection

Changed:

Changelog section has been updated to clarify the definition of Spicy Mint release

Certain footnotes have been updated with more user-friendly hyperlink texts

Removed:

n/a

### 2025 Q4 Release [2025-10-14]

Added:

Changelog section

Changed:

Released document has been locked to prevent accidental edits/changes by readers

Requesting support subsection has been updated to include the Data Platforms Support Form

Role Based Access Control subsection has been updated to include the Airflow RBAC Guide

Using Airflow Variables from the UI subsection has been updated to be more explicit regarding what not to store in Airflow Variables

Staging data in GCS for the raw Snowflake layer subsection has been updated to reflect the org-wide CP Storage Browser role grant

Removed:

n/a

### 2025 Q3 Release [2025-07-14]

Added:

Genesis of the document

Changed:

n/a

Removed:

n/a

|  | Tier 1 | Tier 2 | Tier 3 |

| --- | --- | --- | --- |

| Team responsible & contact | Data Delivery and/or Domain Team | Data Platforms - Solution Architecture | Data Platforms - Data Engineering and/or Enterprise Architecture |

| Description | Users of the Data Engineering platform as well as domain repository owners have responsibility over the individual DAG(s) they have authored and/or approved into their environment(s). This includes first-level troubleshooting such as investigating and resolving basic operational issues or errors in the pipeline. | The solution architecture team can offer advanced technical support to Tier 1 teams for more complex issues that require data platform expertise. Tier 2 will help analyze support requests to determine if they are truly platform related, and escalate to Tier 3 if appropriate. | Tier 3 support is for addressing systemic issues on the platform affecting multiple teams/domains. Once support requests reach this level, the goal will be to provide long-term remediation(s) and/or enhancement(s). |

| Contact | Domain repository owner can be found in each repository’s CODEOWNER file under .github/ | Support Form Email | Email |

| Operator | Function | Level of Recommendation |

| --- | --- | --- |

| EmptyOperator | Does literally nothing - useful as a placeholder / organizer / label for DAGs | Strong |

| KubernetesPodOperator (KPO) | Uses the Kubernetes API to launch a pod in a Kubernetes cluster - recommended for running containerized code within Airflow | Strong |

| EmailOperator | Sends an email - recommended for sending emails from DAGs (you can combine XComs with the html_content parameter to generate insightful email messages!) | Strong |

| BashOperator | Executes commands in a Bash shell - recommended for lightweight Bash operations where container usage may be overkill | Medium |

| AirbyteTriggerSyncOperator | Triggers an existing ConnectionID sync job in Airbyte - recommended for DAGs where you would like to run an Airbyte sync job and attach dependent tasks/jobs before and/or after | Strong |

| BranchPythonOperator (informative blogpost on how to use the operator) | Allows a pipeline to “branch” based on condition(s) evaluated during task runtime - recommended for situations where you’d run different tasks/steps based on logical conditions | Strong |

| PythonOperator | Executes a Python callable - not recommended for usage as containerized code execution through the KPO is available | Weak |

| example_dataset_1 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| example_dataset_2 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

| example_dataset_3 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

| DagRuns created |  |  |  |  |  |  |  | ✅ |  |  |  |  |  | ✅ |

|  | development | production |

| --- | --- | --- |

| Minimum number of required approvers (it doesn’t hurt to ask for more than the minimum 🙂) | 1 | 2 |

| Meaningful pull request title & pull request body that contains a changelog and notes for the reviewer(s) | ✅ | ✅ |

| CODEOWNER approval | ❌ | ✅ |

| Required checks passing | ✅ | ✅ |

| Screenshot(s) of successful DAG run(s) demonstrating positive validation test results during development | ❌ | ✅ |

| Screenshot(s) of GCP Metrics Explorer tool in the event that you need custom resource configurations | ✅ | ✅ |

# Extracted assets

Media files pulled from the OpenXML package (`word/media`, `ppt/media`, or `xl/media`). Plain-language descriptions of these images are added under `# Image descriptions` after vision conversion.

- [airflow-standards-and-best-practices__image4.png](../assets/airflow-standards-and-best-practices__image4.png)
- [airflow-standards-and-best-practices__image6.png](../assets/airflow-standards-and-best-practices__image6.png)
- [airflow-standards-and-best-practices__image8.png](../assets/airflow-standards-and-best-practices__image8.png)
- [airflow-standards-and-best-practices__image11.png](../assets/airflow-standards-and-best-practices__image11.png)
- [airflow-standards-and-best-practices__image5.png](../assets/airflow-standards-and-best-practices__image5.png)
- [airflow-standards-and-best-practices__image9.png](../assets/airflow-standards-and-best-practices__image9.png)
# External links found in the source

- https://github.com/apache/airflow?tab=readme-ov-file#apache-airflow
- https://airflow.apache.org/docs/apache-airflow/2.7.3/core-concepts/variables.html#variables
- https://airflow.apache.org/docs/apache-airflow/2.7.3/best-practices.html#airflow-variables
- https://airflow.apache.org/docs/apache-airflow/2.7.3/authoring-and-scheduling/datasets.html#what-is-a-dataset
- https://github.com/colpal/gke-namespace-git-ops/blob/master/modules/namespace/main.tf#L128-L135
- https://airflow.apache.org/docs/apache-airflow/2.7.3/core-concepts/operators.html
- https://kubernetes.io/docs/concepts/overview/working-with-objects/annotations/
- https://airflow.apache.org/docs/apache-airflow/2.7.3/core-concepts/xcoms.html#xcoms
- https://airflow.apache.org/docs/apache-airflow/2.7.3/best-practices.html#communication
- https://airflow.apache.org/docs/apache-airflow/2.7.3/ui.html#datasets-view
- https://github.com/colpal/airflow/tree/main/images/2.7.3-python3.11-kpo7.14.0-airbyte3.8.1-im/plugins/image_mapper_plugin#image-mapper-plugin
- https://docs.google.com/document/d/1kx10xzLq-A171wydtUJZbbdsbktyU6RyZSVQnDONzj4/edit?usp=sharing
- https://github.com/colpal/airflow?tab=readme-ov-file#valuesyaml
- https://console.cloud.google.com/monitoring/metrics-explorer;duration=PT1H?project=cp-saa-prod-k8s-shared
- https://realpython.com/python-gil/
- https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/#resource-units-in-kubernetes
- https://console.cloud.google.com/monitoring/metrics-explorer;duration=P7D?project=cp-saa-prod-k8s-shared&pageState=%7B%22xyChart%22:%7B%22constantLines%22:%5B%5D,%22dataSets%22:%5B%7B%22plotType%22:%22LINE%22,%22targetAxis%22:%22Y1%22,%22timeSeriesFilter%22:%7B%22aggregations%22:%5B%7B%22crossSeriesReducer%22:%22REDUCE_NONE%22,%22groupByFields%22:%5B%5D,%22perSeriesAligner%22:%22ALIGN_MEAN%22%7D%5D,%22apiSource%22:%22DEFAULT_CLOUD%22,%22crossSeriesReducer%22:%22REDUCE_NONE%22,%22filter%22:%22metric.type%3D%5C%22kubernetes.io%2Fcontainer%2Fmemory%2Fused_bytes%5C%22%20resource.type%3D%5C%22k8s_container%5C%22%20resource.label.%5C%22namespace_name%5C%22%3D%5C%22%5C%22%20metadata.user_labels.%5C%22dag_id%5C%22%3D%5C%22%5C%22%22,%22groupByFields%22:%5B%5D,%22minAlignmentPeriod%22:%2260s%22,%22perSeriesAligner%22:%22ALIGN_MEAN%22%7D%7D%5D,%22options%22:%7B%22mode%22:%22COLOR%22%7D,%22timeshiftDuration%22:%220s%22,%22y1Axis%22:%7B%22label%22:%22%22,%22scale%22:%22LINEAR%22%7D%7D%7D
- https://console.cloud.google.com/monitoring/metrics-explorer;duration=P7D?project=cp-saa-prod-k8s-shared&pageState=%7B%22xyChart%22:%7B%22constantLines%22:%5B%5D,%22dataSets%22:%5B%7B%22plotType%22:%22LINE%22,%22targetAxis%22:%22Y1%22,%22timeSeriesFilter%22:%7B%22aggregations%22:%5B%7B%22crossSeriesReducer%22:%22REDUCE_NONE%22,%22groupByFields%22:%5B%5D,%22perSeriesAligner%22:%22ALIGN_RATE%22%7D%5D,%22apiSource%22:%22DEFAULT_CLOUD%22,%22crossSeriesReducer%22:%22REDUCE_NONE%22,%22filter%22:%22metric.type%3D%5C%22kubernetes.io%2Fcontainer%2Fcpu%2Fcore_usage_time%5C%22%20resource.type%3D%5C%22k8s_container%5C%22%20resource.label.%5C%22namespace_name%5C%22%3D%5C%22%5C%22%20metadata.user_labels.%5C%22dag_id%5C%22%3D%5C%22%5C%22%22,%22groupByFields%22:%5B%5D,%22minAlignmentPeriod%22:%2260s%22,%22perSeriesAligner%22:%22ALIGN_RATE%22%7D%7D%5D,%22options%22:%7B%22mode%22:%22COLOR%22%7D,%22timeshiftDuration%22:%220s%22,%22y1Axis%22:%7B%22label%22:%22%22,%22scale%22:%22LINEAR%22%7D%7D%7D
- https://github.com/colpal/airflow-containers?tab=contributing-ov-file#pull-request--approval-process
- https://airflow.apache.org/docs/apache-airflow/2.7.3/core-concepts/params.html#params
- https://airflow.apache.org/docs/apache-airflow/2.7.3/release_notes.html#the-trigger-ui-form-is-skipped-in-web-ui-if-no-parameters-are-defined-in-a-dag-33351
- https://github.com/hashicorp/consul-template/blob/main/docs/templating-language.md#templating-language
- https://github.com/colpal/Amazon-SES-Service
- https://docs.google.com/document/u/0/d/1Mp6BU9F8tSM1_v18GpCzaliGzjM-8WXib4St8m2rQZo/edit
- https://docs.google.com/document/d/1WurHtmldF9jWJohOe6aPi-2j4Xbc7uXBDuUjdGy6u-w/edit?usp=sharing
- https://docs.aws.amazon.com/pinpoint/latest/userguide/channels-email-deliverability-dashboard-bounce-complaint.html#channels-email-deliverability-dashboard-bounce-complaint-overview
- https://airflow.apache.org/docs/apache-airflow/2.7.3/ui.html
- https://kubernetes.io/docs/concepts/architecture/
- https://cloud.google.com/kubernetes-engine/docs
- https://github.com/colpal/gke-namespace-git-ops
- https://console.cloud.google.com/welcome?inv=1&invt=Ab0Rpw&project=cp-saa-prod-k8s-shared
- https://en.wikipedia.org/wiki/Producer%E2%80%93consumer_problem
- https://airflow.apache.org/docs/apache-airflow/2.7.3/authoring-and-scheduling/datasets.html
- https://colgategit.freshservice.com/support/catalog/items/365
- https://github.com/colpal/cloudeng-tf/tree/main/prd/cp-gcp-prod-ingestion
- https://github.com/colpal/airflow
- https://airflow.apache.org/docs/apache-airflow/2.7.3/howto/add-owner-links.html
- https://github.com/colpal/gke-namespace-git-ops?tab=readme-ov-file#creating-a-namespace
- https://airflow.apache.org/docs/apache-airflow/2.7.3/howto/add-dag-tags.html
- https://github.com/colpal/airflow/blob/main/.github/workflows/user-permissions-cleaner.yaml
- https://github.com/colpal/airflow?tab=readme-ov-file#permissionsyaml
- https://console.cloud.google.com/welcome?inv=1&invt=Ab1rkw&project=cp-gcp-prod-ingestion
- https://airflow.apache.org/docs/apache-airflow/2.7.3/security/access-control.html#viewer
- https://github.com/colpal/cloudeng-tf/tree/main/dev/cp-gcp-dev-ingestion
- https://console.cloud.google.com/welcome?inv=1&invt=Ab1rkw&project=cp-gcp-dev-ingestion
- https://en.wikipedia.org/wiki/Mailto
- https://developer.hashicorp.com/vault/docs/deploy/kubernetes/injector/annotations#vault-hashicorp-com-role
- https://developer.hashicorp.com/vault/docs/deploy/kubernetes/injector/annotations#vault-hashicorp-com-agent-pre-populate-only
- https://developer.hashicorp.com/vault/docs/agent-and-proxy/agent/template#templating-language
- https://developer.hashicorp.com/vault/docs/deploy/kubernetes/injector/annotations#vault-hashicorp-com-agent-inject-template
- … and 54 more

# Image descriptions

Plain-language text transcribed or described from extracted media so agents can use the visuals without opening the binary files.

## airflow-standards-and-best-practices__image4.png

Google Cloud Monitoring "Select a metric" dialog with search "cpu" and three columns: Active Resources (Kubernetes Container selected among Cloud SQL, K8s Node/Scale, VM Instance), Active Metric Categories (Container, 5 metrics), and Active Metrics listing kubernetes.io/container/cpu metrics (limit utilization, request utilization, usage time, limit cores, request cores). Selection preview shows "Kubernetes Container > container"; toggle "Show only active resources & metrics" is on; Reset, Cancel, and Apply actions.

## airflow-standards-and-best-practices__image6.png

GitHub-rendered README for a DAGs repository. Overview: hosts Airflow DAGs. Rules (1–4): must follow Data Engineering Platform standards, DAGs only in subfolders under dags/ (zero at root), new subfolders need central Platform team review, reviewers should reject non-compliant PRs. Structure lists dags/dbt/* (DBT DAGs), dags/ingestion/* (into raw Snowflake), dags/_variables.py (global variables), and to contact Platform if layout does not fit.

## airflow-standards-and-best-practices__image8.png

Flowchart titled "3-Tier Support Model Workflow" in three columns: Tier 1 (Data Delivery/Domain), Tier 2 (Data Platform Solution Architecture), Tier 3 (Data Platform/Enterprise Architecture). Tier 1: Issue Observed → check GCP/Airflow playbook → initial troubleshooting/DQ checks → decision to resolve (Monitor & Verify) or escalate (gather info → Tier 2). Tier 2: receives ingestion/delivery issues → deeper analysis → resolve (communicate to Tier 1) or escalate systemic issues to Tier 3. Tier 3: troubleshoot → strategic guidance → long-term/architectural fix → communicate and implement. Shapes: green start, blue steps, red decisions, black terminals; vertical escalation up tiers, feedback loops down.

## airflow-standards-and-best-practices__image11.png

Decorative logo/icon; no substantive diagram text. Red Colgate wordmark with registered trademark beside lowercase "data platforms," above a graphic of eight red circles linked by vertical bars in three columns.

## airflow-standards-and-best-practices__image5.png

Same GCP metric picker UI with search "memory utilization." Left column lists Popular/Active resources including Kubernetes Container. Middle highlights Container (2 metrics). Right lists Memory limit utilization and Memory request utilization (kubernetes.io/container/memory/...). Breadcrumb preview "Kubernetes Container > container"; active-resources toggle enabled.

## airflow-standards-and-best-practices__image9.png

Decorative logo/icon; no substantive diagram text. Black GitHub Octocat silhouette inside a dark gray circle on black background.

[^src-0b622e]: Airflow Standards & Best Practices.docx
