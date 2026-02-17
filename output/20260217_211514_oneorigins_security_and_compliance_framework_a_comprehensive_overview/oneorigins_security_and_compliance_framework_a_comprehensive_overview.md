# OneOrigin's Security and Compliance Framework: A Comprehensive Overview

## Introduction: Setting the Stage for Security and Compliance

Welcome to OneOrigin, where our mission is to empower businesses with innovative SaaS solutions. In today's digital landscape, security and compliance are not just buzzwords; they are the cornerstones of trust and reliability, especially for SaaS companies handling sensitive data.

This blog post aims to provide a comprehensive overview of OneOrigin's robust security and compliance framework. Our framework is designed to protect customer data, ensure operational integrity, and maintain the highest standards of ethical conduct.

We will delve into the key components that constitute our framework, including:

*   **Risk Management:** Our systematic approach to identifying, assessing, and mitigating information security risks, ensuring the safety of customer data.
*   **Data Retention:** Standardized procedures for the secure retention, maintenance, and disposal of data, aligning with SOC 2 requirements and legal obligations.
*   **Code of Conduct:** Guiding principles for ethical behavior, fostering a respectful and collaborative environment for all stakeholders.
*   **Infrastructure Security:** A detailed look at the measures we take to protect our systems and data from unauthorized access and cyber threats.

## Risk Management Framework: Identifying and Mitigating Threats

OneOrigin's Risk Management Framework provides a systematic approach to information security risk management. Its purpose is to identify, assess, treat, and continuously monitor risks that could potentially impact customer data and OneOrigin's operations.

Our risk assessment methodology begins with asset-based risk identification, where we identify and categorize critical assets. We then perform risk analysis and rating to determine the likelihood and impact of potential threats. Finally, we conduct a control assessment to evaluate the effectiveness of existing security measures.

Based on the risk assessment, OneOrigin employs several risk treatment options. These include:
*   **Mitigate:** Implementing controls to reduce the risk.
*   **Accept:** Acknowledging the risk and consciously deciding to accept it.
*   **Monitor:** Continuously observing the risk and related controls.
*   **Transfer:** Shifting the risk to a third party, such as through insurance.

The risk management process involves an annual comprehensive assessment to identify and evaluate risks across the organization. Quarterly risk reviews are conducted to monitor existing risks and identify any new or emerging threats. Furthermore, event-driven updates are performed whenever significant changes occur in the environment or threat landscape.

Clear roles and responsibilities are defined to ensure effective risk management. Executive Leadership provides overall direction and support. Operational Risk Management, including IT and CloudOps, is responsible for the primary risk management activities. Support Functions such as HR and Administration/Facilities also play a crucial role in identifying and mitigating risks within their respective areas.

## Data Retention Policy: Ensuring Secure Data Lifecycle Management

OneOrigin's Data Retention Policy establishes standardized procedures for the secure and compliant lifecycle management of data. This policy governs the retention, maintenance, and disposal of all data collected, processed, and stored by OneOrigin, ensuring adherence to SOC 2 requirements and other applicable regulations.

Data is classified into categories: **Customer Data** (information provided by or generated about customers), **System Data** (logs and metrics related to system operations), **Business Records** (financial and administrative documents), and **Operational Data** (data used for day-to-day business activities).

Retention schedules are defined for each data category to balance business needs with compliance requirements. These schedules dictate how long data is stored, aligning with SOC 2 standards and legal obligations.

Our data disposal process ensures the secure and irreversible deletion of data when it reaches the end of its retention period. This process minimizes the risk of unauthorized access or data breaches.

OneOrigin also has established procedures for handling customer data requests, including data access and data portability requests, in compliance with privacy regulations.

Compliance activities, including regular policy reviews and preparation for SOC 2 audits, ensure the ongoing effectiveness of our data retention practices.

## Code of Conduct: Fostering an Ethical and Compliant Workplace

OneOrigin's Code of Conduct (COC) serves as a cornerstone of our commitment to ethical behavior and compliance. It provides employees with clear guidelines and expectations for navigating ethical issues in the workplace. The COC ensures we conduct business ethically and in compliance with all applicable laws and regulations.

Key policy topics within the COC include Compliance with the Law, emphasizing adherence to legal standards in all business activities, Protection of Company Property, safeguarding OneOrigin's assets and resources, and Professionalism, promoting respectful and ethical interactions with colleagues, supervisors, and clients.

We believe a respectful and collaborative work environment is crucial. The COC encourages open communication and expects all employees to contribute to a positive atmosphere, avoiding offensive behavior, serious disputes, and any actions that disrupt the workplace.

Violations of the COC will result in disciplinary action, the severity of which will depend on the nature and impact of the violation. The COC is a living document, subject to amendments as needed to reflect evolving legal and ethical standards. A detailed document history is maintained to track all changes.

## Infrastructure and Services: Securing the Production Environment

OneOrigin's production environment is hosted on Amazon Web Services (AWS) in the N. Virginia (us-east-1) region, under AWS Account Number 607501192663. This robust infrastructure is designed with security and compliance as paramount concerns.

Our services are accessible through the following domain URLs:

*   API subdomain: `api.airr.one`
*   Dashboard/Console: `airr.one`
*   Client-specific dashboard/console: `client.airr.one`
*   Web socket implementation: `ws.airr.one`
*   Email subdomain: `email.airr.one`

For whitelisting purposes, the NAT Gateway IP address `23.22.194.31` should be used. This ensures that only authorized traffic can access our production environment.

Application Load Balancer (ALB) rules manage incoming traffic, directing it to the appropriate target groups. For example, traffic to `ws.airr.one/*` is routed to the `airr-prod-notify-service`, while `api.airr.one/auth/*` goes to `airr-prod-auth-service`. Other rules direct traffic based on host headers and path patterns to services like `airr-prod-core-service` and `airr-prod-orc-service`. All other traffic for `airr.one` or `.airr.one` goes to the frontend service `airr-prod-fe-service`.

Secrets are securely managed using AWS Secrets Manager. Key secrets include:

*   `core_service`: `REDIS_URL`
*   `db_service`: `MONGO_URI`
*   `orc_service/airr_orc_auth_secret`: Used to validate microservice auth tokens in `airr-orc-service`.
*   `notify_service`: `REDIS_URL`
*   `auth_service`: `COGNITO_CLIENT_ID`, `COGNITO_CLIENT_SECRET`, `COGNITO_USER_POOL_ID`, `INTERNAL_AUTH_SECRET`
*   `rabbitmq_url`: RabbitMQ connection string.
*   `ocr_service`: `docai_service_account_key` (for OCR service).
*   `llm_service`: `AWS_BUCKET_NAME`, `AWS_REGION_NAME`, `AZURE_OPENAI_API_KEY`, `DLX_EXCHANGE`, `DLX_ROUTING_KEY`, `ENVIRONMENT`, `EXCHANGE_NAME`, `GPT_MODEL`, `LLM_AZURE_API_KEY`, `LLM_AZURE_API_VERSION`. These secrets are used by the LLM service.

## Compliance and Certifications: Demonstrating Commitment to Security

At OneOrigin, we understand that security and compliance are paramount. We are committed to adhering to industry-leading standards, as demonstrated through our efforts to achieve and maintain relevant certifications. A cornerstone of our compliance program is SOC 2 (System and Organization Controls 2). We are dedicated to achieving SOC 2 compliance to demonstrate our commitment to securely managing your data and protecting your interests.

These certifications offer significant benefits to our customers and stakeholders. They provide assurance that OneOrigin has undergone rigorous independent audits and meets stringent requirements for data security, availability, processing integrity, confidentiality, and privacy. This builds trust and confidence in our services and reinforces our dedication to responsible data handling.

Maintaining compliance is an ongoing process. We conduct regular internal reviews and undergo annual comprehensive assessments to ensure we meet the necessary standards. These reviews include SOC 2 audit preparation to ensure we maintain compliance. Our commitment extends beyond initial certification, with ongoing efforts to improve our security and compliance posture, adapting to the evolving threat landscape and regulatory requirements [Source](https://www.aicpa.org/audit-standards/soc-2).

## Conclusion: A Secure Foundation for the Future

OneOrigin's security and compliance framework is built upon key components like comprehensive risk management, a robust code of conduct, and diligent data retention policies. We are dedicated to continuous improvement, proactively adapting to new threats and evolving regulatory landscapes to safeguard your valuable data.

We invite you to delve deeper into our security practices. Contact us with any questions you may have about our commitment to security and compliance. Thank you for your time and consideration.
