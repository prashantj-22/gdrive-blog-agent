# OneOrigin's Commitment to Security and Compliance: A Deep Dive into Our Policies

## Introduction: Why Security and Compliance Matter at OneOrigin

At OneOrigin, security and compliance are more than just policies; they are the bedrock of our operations and the foundation of the trust we build with our customers. Security, in our context, refers to the measures we take to protect data and systems from unauthorized access, use, disclosure, disruption, modification, or destruction. Compliance signifies our adherence to relevant laws, regulations, and industry standards, such as SOC 2.

A robust security and compliance posture is crucial for several reasons. First and foremost, it safeguards our customers' sensitive information, ensuring its confidentiality, integrity, and availability. Secondly, it ensures business continuity by minimizing disruptions caused by security incidents or compliance violations. Finally, it fosters trust with our customers, partners, and stakeholders, demonstrating our commitment to responsible data handling and ethical business practices.

This blog post aims to provide transparency into OneOrigin's commitment to security and compliance by outlining some of our key policies and practices. We will delve into our Risk Management Framework, which guides how we identify, assess, and mitigate risks. We will also explore our Data Retention Policy, detailing how we manage data throughout its lifecycle, from creation to disposal. Lastly, we will discuss our Code of Conduct, which sets the ethical standards for our employees and partners. As part of our infrastructure security, we leverage the AWS environment and implement rigorous secrets management, ensuring the confidentiality of sensitive credentials.

## Risk Management Framework: Identifying, Assessing, and Mitigating Risks

OneOrigin's Risk Management Framework provides a systematic approach to information security risk management. Its purpose is to identify, assess, treat, and monitor risks to protect customer data and ensure business continuity.

Our risk assessment methodology includes:

*   **Asset-based risk identification:** Identifying critical assets and potential threats.
*   **Risk analysis and rating:** Analyzing the likelihood and impact of identified risks to determine their severity.
*   **Control assessment:** Evaluating the effectiveness of existing controls in mitigating identified risks.

Based on the risk assessment, OneOrigin employs the following risk treatment options:

*   **Mitigate:** Implementing controls to reduce the likelihood or impact of the risk.
*   **Accept:** Consciously acknowledging and accepting the risk, typically for low-impact scenarios.
*   **Monitor:** Continuously observing the risk and related controls for changes in effectiveness or impact.
*   **Transfer:** Shifting the risk to a third party, such as through insurance or outsourcing.

Roles and responsibilities within the framework are clearly defined:

*   **Executive Leadership:** Provides oversight and strategic direction.
*   **Operational Risk Management:** Includes the IT and CloudOps Manager (primary risk manager) and Risk Owners (various roles), responsible for day-to-day risk management activities.
*   **Support Functions:** HR and Admin/Facilities, contribute to risk management through policy enforcement and physical security measures.

The risk management process includes an annual comprehensive assessment, quarterly risk reviews, and event-driven updates to address emerging threats or changes in the environment. This framework is also integrated with our SOC 2 compliance efforts, ensuring that our risk management practices align with industry best practices and regulatory requirements.

![OneOrigin Risk Management Framework](images/risk_management_framework.png)
*The OneOrigin Risk Management Framework outlines the process for identifying, assessing, treating, and monitoring information security risks.*

## Data Retention Policy: Securely Managing Data Throughout Its Lifecycle

Our Data Retention Policy standardizes the retention, maintenance, and secure disposal of all data collected, processed, and stored by OneOrigin. This policy ensures compliance with SOC 2 requirements and demonstrates our commitment to responsible data stewardship.

The objectives of this policy are:

*   **Compliance:** Meeting SOC 2 Type II audit requirements and all applicable legal obligations.
*   **Risk Management:** Minimizing legal, operational, and security risks linked to data retention.
*   **Operational Efficiency:** Optimizing storage costs and system performance via systematic data lifecycle management.
*   **Customer Trust:** Showing responsible data stewardship to customers and stakeholders.
*   **Consistency:** Ensuring uniform data handling practices across the organization.

OneOrigin classifies data into the following categories:

*   **Customer Data:** Data directly provided by customers or generated through their use of our services.
*   **System Data:** Logs and metrics related to the performance and security of our systems.
*   **Business Records:** Financial documents, contracts, and other records necessary for business operations.
*   **Operational Data:** Data used for internal analytics and reporting.

Retention schedules vary by data category, balancing business needs with compliance requirements.

Several key roles ensure the policy's effectiveness:

*   **Data Steward:** Responsible for data governance and classification.
*   **IT Operations Team:** Manages the technical aspects of data retention and disposal.
*   **Customer Success/Support Team:** Handles customer data requests.
*   **All Employees:** Responsible for adhering to the policy in their daily activities.

Our data retention and disposal processes include procedures for handling customer data requests and data portability requests, ensuring we respect customer rights and comply with relevant regulations.

![Data Retention Lifecycle](images/data_retention_lifecycle.png)
*Data Retention Policy: Securely Managing Data Throughout Its Lifecycle*

## Code of Conduct: Upholding Ethical Standards and Expected Employee Behavior

Our Code of Conduct (COC) serves as a guide for all OneOrigin personnel, providing a framework for recognizing and addressing ethical dilemmas encountered in the workplace. It emphasizes our commitment to conducting business ethically and in compliance with all applicable laws and regulations.

The COC's scope extends to all employees, members of the Board of Directors, contractors, and consultants associated with OneOrigin. It outlines expectations for behavior towards colleagues, supervisors, clients, and the organization as a whole.

Key policy topics covered include compliance with the law, the protection of company property, and the maintenance of professionalism in all interactions. We expect all employees to foster a well-organized, respectful, and collaborative work environment, avoiding offensive behavior, serious disputes, and any actions that disrupt the workplace.

Violations of the COC may result in disciplinary action, the severity of which will depend on the nature and impact of the violation. The COC is periodically reviewed and may be amended as needed to reflect evolving legal and ethical standards.

## Infrastructure and Security: Protecting Data in the AWS Environment

OneOrigin leverages the robust and secure Amazon Web Services (AWS) environment to host its platform. Our production environment resides in the N.Virginia (us-east-1) region, under AWS account number 607501192663.

To ensure the confidentiality of sensitive information, we employ AWS Secrets Manager for centralized secrets management. This service allows us to securely store and manage critical credentials, such as database connection strings (MONGO_URI), API keys for various services (e.g., docai_service_account_key for OCR service, AZURE_OPENAI_API_KEY for LLM service), and internal authentication secrets (INTERNAL_AUTH_SECRET).

Our network architecture includes a NAT Gateway with IP address 23.22.194.31 for secure outbound communication and Application Load Balancer (ALB) rules to properly route traffic to our services. These rules are configured based on host headers and path patterns to ensure the correct service receives the request.

OneOrigin utilizes distinct domain URLs for various services, including api.airr.one for the API, airr.one for the main dashboard, client.airr.one for client-specific consoles, ws.airr.one for web socket communications, and email.airr.one for email services. These are registered under the CloudMap domain name app.local.

Furthermore, we implement network segmentation and strict access controls to protect sensitive data. This layered approach restricts access to resources based on the principle of least privilege, minimizing the potential impact of any security incident.

![AWS Secrets Management Architecture](images/aws_secrets_management.png)
*OneOrigin uses AWS Secrets Manager to manage sensitive credentials*

## Compliance Activities: SOC 2 and Beyond

At OneOrigin, we understand that security and compliance are paramount. SOC 2 compliance is a cornerstone of our commitment to protecting customer data and ensuring the reliability of our services. A SOC 2 audit assesses our controls related to security, availability, processing integrity, confidentiality, and privacy. Achieving SOC 2 compliance demonstrates our ability to meet high standards in these critical areas, providing assurance to our customers that their data is handled securely and responsibly.

The SOC 2 audit process involves a thorough examination of our policies, procedures, and infrastructure by an independent auditor. This includes assessing the design and operating effectiveness of our controls. Successful completion of the audit results in a SOC 2 report, which validates our compliance and can be shared with customers to provide transparency and build trust.

Beyond SOC 2, we are committed to adhering to other relevant compliance frameworks. While specific regulations like GDPR or HIPAA may not be directly applicable, we align our practices with industry best practices for data protection and privacy. Our Risk Management Framework guides our approach to identifying, assessing, and mitigating risks, ensuring continuous improvement in our security posture. [Source](www.oneorigin.us)

Our compliance activities are regularly reviewed and updated to adapt to evolving threats and regulatory changes. This includes annual comprehensive assessments, quarterly risk reviews, and event-driven updates to address emerging issues. This proactive approach ensures that our controls remain effective and aligned with the latest standards.

Ultimately, our commitment to compliance is about building and maintaining customer trust. By adhering to rigorous standards and continuously improving our security practices, we aim to provide our customers with the confidence that their data is safe and secure with OneOrigin.

## Continuous Improvement: Our Ongoing Commitment to Security and Compliance

At OneOrigin, we recognize that security and compliance are not static achievements but rather ongoing processes that demand continuous attention and improvement. Our commitment is to provide a secure and compliant environment that evolves with the ever-changing landscape of threats and regulations.

We actively monitor emerging threats, regulatory updates, and industry best practices to adapt our policies and procedures accordingly. Our Risk Management Framework (v2025.1) outlines the process for identifying, assessing, treating, and monitoring information security risks. This includes annual comprehensive assessments, quarterly risk reviews, and event-driven updates.

Employee training and awareness are also crucial components of our security posture. We ensure that all employees understand their roles and responsibilities in maintaining a secure environment, as highlighted in our Code of Conduct (2025).

Looking ahead, we are committed to further enhancing our security and compliance measures. We are exploring new technologies and methodologies to strengthen our defenses and streamline our compliance efforts. Our Data Retention Policy (v2025.1) ensures compliance with SOC 2 requirements and applicable legal obligations.

OneOrigin is dedicated to providing our customers and stakeholders with a secure and compliant environment they can trust.

## Conclusion: Building Trust Through Transparency

In this post, we've explored OneOrigin's key security and compliance policies, including our Risk Management Framework, Data Retention Policy, and Code of Conduct. These policies reflect our proactive approach to safeguarding data, ensuring ethical conduct, and adhering to industry best practices like SOC 2.

OneOrigin is dedicated to maintaining a robust security and compliance posture. We believe transparency is crucial for building trust with our customers and partners. We appreciate you taking the time to understand our commitment.

If you have any further questions or would like to learn more about our policies and practices, please don't hesitate to contact us at info@oneorigin.us. We are always available to provide further information.
