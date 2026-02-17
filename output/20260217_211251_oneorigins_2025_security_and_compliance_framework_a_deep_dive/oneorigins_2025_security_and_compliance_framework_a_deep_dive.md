# OneOrigin's 2025 Security and Compliance Framework: A Deep Dive

## Introduction: Setting the Stage for Security and Compliance

At OneOrigin, our mission is to provide innovative solutions while upholding the highest standards of security and compliance. We understand that maintaining customer trust and business integrity hinges on a robust security and compliance posture.

This blog post offers an overview of OneOrigin's security and compliance frameworks for 2025. These frameworks provide a structured approach to safeguarding data, managing risks, and ensuring ethical conduct across the organization. We'll delve into key areas including our Risk Management Framework, Data Retention Policy, Code of Conduct, and Infrastructure & Secrets Management practices.

These frameworks are not just internal guidelines; they are integral to our SOC 2 compliance efforts, demonstrating our commitment to industry-leading security practices. By adhering to these frameworks, we ensure the confidentiality, integrity, and availability of our services and customer data.

## Risk Management Framework: Identifying and Mitigating Threats

OneOrigin's Risk Management Framework provides a systematic approach to information security. Its purpose is to identify, assess, treat, and continuously monitor risks that could impact customer data and business operations.

Our risk identification process is asset-based, focusing on identifying potential threats to critical assets. Once identified, risks undergo a thorough analysis and rating based on likelihood and potential impact. This analysis informs the prioritization of risk mitigation efforts.

The framework provides several risk treatment options: mitigate, accept, monitor, and transfer. Mitigation involves implementing controls to reduce the likelihood or impact of a risk. Acceptance is a conscious decision to acknowledge a risk and its potential consequences. Monitoring involves tracking risks over time to detect changes in likelihood or impact. Transferring risk involves shifting the responsibility for a risk to a third party, such as through insurance.

Risk treatment decisions are guided by predefined criteria, considering both the risk level and relevant business considerations. High-level risks typically require mitigation, while lower-level risks may be accepted or monitored.

The Risk Management Framework assigns clear roles and responsibilities. Executive Leadership provides oversight and support. The IT and CloudOps Manager serves as the primary risk manager. Risk Owners, in various roles across the organization, are accountable for managing specific risks within their areas of responsibility.

![Risk Management Framework Flowchart](images/risk_management_flowchart.png)
*OneOrigin's Risk Management Process*

## Data Retention Policy: Ensuring Secure Data Lifecycle Management

OneOrigin's Data Retention Policy establishes standardized procedures for the secure and compliant handling of data throughout its lifecycle, from creation to disposal. This policy ensures that data is managed effectively, meeting both business needs and regulatory requirements.

The objectives of the Data Retention Policy are multifaceted: ensuring compliance with SOC 2 standards, mitigating risks associated with data retention, enhancing operational efficiency by optimizing storage and system performance, fostering customer trust through responsible data stewardship, and maintaining consistency in data management practices across the organization.

Our policy categorizes data into four main types: Customer Data, System Data, Business Records, and Operational Data. Each category is subject to specific retention schedules to align with legal, regulatory, and business requirements.

Customer data retention is defined by contractual obligations and legal requirements. System data, crucial for maintaining system integrity, is retained for a period necessary for troubleshooting and performance monitoring. Business records, vital for financial and legal compliance, are stored in accordance with statutory requirements. Operational data, used for day-to-day activities, has a retention period based on its ongoing utility.

Key roles and responsibilities are assigned to ensure the policy's effective implementation. The Data Steward oversees the policy's adherence, while the IT Operations Team handles the technical aspects of data retention and disposal. The Customer Success/Support Team manages customer data requests, and all employees are responsible for adhering to the policy in their daily activities.

The implementation of the Data Retention Policy involves a structured data retention process and a secure data disposal process. These processes ensure that data is retained for the appropriate duration and securely disposed of when it is no longer needed, minimizing risks and maintaining compliance.

![Data Retention Lifecycle Diagram](images/data_retention_lifecycle.png)
*Data Retention Policy Lifecycle*

## Code of Conduct: Fostering Ethical Behavior and a Compliant Workplace

OneOrigin's Code of Conduct (COC) serves as a cornerstone for ethical behavior and a respectful workplace. Its primary purpose is to guide employees in recognizing and addressing ethical issues encountered in their daily work. The COC ensures compliance with all applicable laws and regulations, reinforcing OneOrigin's commitment to conducting business ethically.

Key policy topics include the Protection of Company Property, emphasizing the responsible use and safeguarding of OneOrigin's assets, and Professionalism, which outlines expectations for employee conduct towards colleagues, supervisors, and clients.

Violations of the COC may result in disciplinary actions, underscoring the importance of adherence to these guidelines. OneOrigin promotes freedom of expression and open communication while expecting all employees to foster a well-organized, respectful, and collaborative environment, avoiding disputes and workplace disruptions.

## Infrastructure and Secrets Management in Airr - PROD

The Airr - PROD environment is OneOrigin's dedicated production space, crucial for delivering our services reliably and securely. This environment operates within the AWS cloud, specifically under account number 607501192663 in the N. Virginia (us-east-1) region.

Several key domain URLs facilitate access to different services within Airr - PROD. These include `api.airr.one` for the API subdomain, `airr.one` for the main dashboard and console, `client.airr.one` for client-specific consoles, `ws.airr.one` for the web socket implementation, and `email.airr.one` for email services. The CloudMap domain name is `app.local`.

To enhance security, a NAT Gateway with IP address `23.22.194.31` is used for whitelisting IP addresses, controlling external access to our resources.

Application Load Balancer (ALB) rules govern traffic routing to various target groups, ensuring requests are directed to the appropriate services. For instance, traffic to `ws.airr.one/*` is routed to the `airr-prod-notify-service`, while requests to `api.airr.one/auth/*` are directed to the `airr-prod-auth-service`. Other rules route traffic based on path patterns and host headers, ensuring efficient and secure routing.

Sensitive information is securely stored and managed using AWS Secrets Manager. This includes database credentials (e.g., `MONGO_URI` for `db_service`), API keys, and other confidential data required by our microservices. Examples of secrets stored include `REDIS_URL` for the `core_service` and `notify_service`, Cognito credentials for the `auth_service`, and keys for the OCR and LLM services, such as the `docai_service_account_key` and `AZURE_OPENAI_API_KEY`. These secrets are essential for the proper functioning and security of our production environment.

![Infrastructure and Secrets Management Diagram](images/infrastructure_secrets_management.png)
*Airr - PROD Infrastructure and Secrets Management*

## SOC 2 Compliance Integration

OneOrigin's commitment to security and compliance is evident in how our frameworks align with SOC 2 trust service principles.

Our **Risk Management Framework** directly supports the 'Security' principle. It establishes a systematic approach to identify, assess, and mitigate risks to our systems and data, ensuring robust protection against potential threats. The framework mandates annual comprehensive assessments, quarterly reviews, and event-driven updates to maintain its effectiveness.

The **Data Retention Policy** is crucial for upholding the 'Confidentiality' and 'Availability' principles. By defining standardized procedures for data retention, maintenance, and secure disposal, we ensure data is properly managed and protected throughout its lifecycle, meeting SOC 2 requirements.

The **Code of Conduct** reinforces our control environment, a critical aspect of SOC 2 compliance. It promotes security awareness and appropriate behavior among all employees and stakeholders, contributing to a culture of security consciousness.

Our **Infrastructure & Secrets Management** protocols are designed to prevent unauthorized access and data breaches, aligning with multiple SOC 2 trust service principles. Robust management of infrastructure and secrets is vital for safeguarding data and systems.

To ensure ongoing compliance and effectiveness, each framework undergoes regular review. The Risk Management Framework undergoes reviews quarterly and annually, while the Data Retention Policy is reviewed annually.

## Conclusion: OneOrigin's Commitment to Security and Compliance

In summary, OneOrigin's 2025 security and compliance frameworks demonstrate a robust approach to data protection and regulatory adherence. Our Risk Management Framework establishes a systematic methodology for identifying, assessing, and mitigating risks. The Data Retention Policy ensures the responsible handling and secure disposal of data, aligning with SOC 2 requirements. Finally, our Code of Conduct sets clear expectations for ethical behavior across the organization.

OneOrigin is dedicated to maintaining a strong security and compliance posture, understanding that this is an ongoing effort. We continuously monitor and update our frameworks to address emerging threats and evolving regulations.

For further information or clarification on any aspect of our security and compliance programs, please do not hesitate to contact us.

Thank you for taking the time to understand OneOrigin's commitment to security and compliance.