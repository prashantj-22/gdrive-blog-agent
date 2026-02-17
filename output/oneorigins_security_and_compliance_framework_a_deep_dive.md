# OneOrigin's Security and Compliance Framework: A Deep Dive

## Introduction: Setting the Stage for Security and Compliance at OneOrigin

OneOrigin is dedicated to providing innovative solutions while prioritizing the security and privacy of our customers' data. In today's digital landscape, a robust security and compliance framework is not merely an option, but a necessity. It serves as the bedrock for building customer trust, safeguarding sensitive information, and ensuring the continuity of our services.

A comprehensive security and compliance framework plays a critical role in protecting sensitive data and maintaining customer trust. The threat landscape is constantly evolving, with cyberattacks becoming more sophisticated and frequent. Recent studies indicate a significant increase in ransomware attacks targeting cloud environments, with the average cost of a data breach reaching millions of dollars [Source: IBM Cost of a Data Breach Report 2023](https://www.ibm.com/security/data-breach). Furthermore, stringent data protection regulations like GDPR and CCPA demand that organizations implement robust security measures and demonstrate compliance [Source: GDPR.eu](https://gdpr.eu/).

This blog post aims to provide a detailed overview of OneOrigin's security and compliance framework, highlighting the key elements that underpin our commitment to data protection and regulatory adherence. We will delve into crucial aspects such as:

*   **Risk Management:** Our systematic approach to identifying, assessing, and mitigating security risks.
*   **Data Retention:** Standardized procedures for the retention, maintenance, and secure disposal of data.
*   **Code of Conduct:** Ethical guidelines for employees ensuring responsible behavior and a secure work environment.
*   **SOC 2:** Our commitment to meeting the rigorous requirements of SOC 2 Type II certification.
*   **Information Security:** Policies and practices designed to protect the confidentiality, integrity, and availability of information assets.
*   **Cloud Infrastructure:** Security measures implemented within our cloud environment to protect data and systems.
*   **Microservices:** Secure development and deployment practices for our microservices architecture.

## Risk Management Framework: Identifying, Assessing, and Mitigating Risks

OneOrigin's Risk Management Framework provides a structured and systematic approach to information security risk management. Its purpose is to identify, assess, treat, and monitor risks that could impact the confidentiality, integrity, and availability of customer data and OneOrigin's systems. The framework's scope encompasses all aspects of OneOrigin's operations, data, and systems. It is integrated with our security policies to ensure a cohesive and comprehensive security posture.

Our risk identification methodology is asset-based, meaning we focus on identifying the assets that need protection and the potential threats and vulnerabilities that could affect them. This involves cataloging hardware, software, data, and personnel, then considering potential risks.

Risk analysis and rating are performed to determine the level of risk associated with each identified threat. This process considers the likelihood of the threat occurring and the potential impact on the business. Risk levels are categorized (e.g., High, Medium, Low) to prioritize risk treatment efforts.

OneOrigin employs a range of risk treatment options, including:

*   **Mitigate:** Implementing controls to reduce the likelihood or impact of the risk.
*   **Accept:** Consciously acknowledging the risk and deciding to take no further action (typically for low-level risks).
*   **Monitor:** Continuously observing the risk to detect any changes in likelihood or impact.
*   **Transfer:** Shifting the risk to a third party, such as through insurance or outsourcing.

Effective risk management requires clearly defined roles and responsibilities. Executive Leadership (CEO, COO, CTO) provides oversight and ensures resources are available for risk management activities. The IT and CloudOps Manager serves as the Primary Risk Manager, responsible for implementing and maintaining the Risk Management Framework. Risk Owners, in various roles across the organization, are accountable for managing specific risks within their areas of responsibility.

The risk management process involves ongoing activities to ensure risks are continuously identified, assessed, and addressed. This includes annual comprehensive risk assessments to provide a broad overview of the organization's risk landscape, quarterly risk reviews to monitor existing risks and identify new ones, and event-driven updates triggered by significant changes in the environment or new threat intelligence.

![Risk Management Framework Diagram](images/risk_management_framework.png)
*OneOrigin's Risk Management Framework*

## Data Retention Policy: Managing Data Throughout Its Lifecycle

OneOrigin's Data Retention Policy establishes standardized procedures for the retention, maintenance, and secure disposal of data collected, processed, and stored by OneOrigin Inc. The policy's primary purpose is to ensure compliance with SOC 2 requirements and other applicable legal obligations, demonstrating our commitment to responsible data stewardship.

The policy applies to all data under OneOrigin's control, encompassing all employees and members of the Board of Directors of the Company. It also applies to individuals who serve the Company on contract, subcontract, retainer, consultant or any other such basis. This includes, but is not limited to, data stored in databases, file systems, cloud storage, and physical media.

Data is classified into the following categories, each with specific retention requirements:

*   **Customer Data:** Information provided by customers or generated through their use of our services.
*   **System Data:** Logs and performance metrics generated by OneOrigin's systems and infrastructure.
*   **Business Records:** Financial documents, contracts, and other records related to OneOrigin's business operations.
*   **Operational Data:** Data used for day-to-day operations, such as project management data and internal communications.

Retention schedules vary depending on the data category. For instance, customer data may be retained for the duration of the service agreement plus a specified period for legal or regulatory reasons, while system data might be retained for a shorter period to optimize storage costs. Business records are retained in accordance with legal and accounting requirements.

Several roles are crucial to the successful implementation of this policy:

*   **Data Steward:** Responsible for defining data classification and retention requirements.
*   **IT Operations Team:** Responsible for implementing and maintaining data retention and disposal processes.
*   **Customer Success/Support Team:** Responsible for handling customer data requests, including data portability.
*   **All Employees:** Responsible for adhering to the Data Retention Policy and following established procedures.

The data retention process involves identifying data that has reached the end of its retention period and securely disposing of it. The data disposal process ensures that data is permanently deleted or anonymized to prevent unauthorized access, aligning with industry best practices and compliance standards.

![Data Retention Lifecycle Diagram](images/data_retention_lifecycle.png)
*Data Retention Lifecycle*

## Code of Conduct: Guiding Ethical Behavior and Professionalism

OneOrigin's Code of Conduct (COC) is designed to guide employees in recognizing and addressing ethical issues in the workplace. Its purpose is to ensure compliance with all applicable laws and regulations and to promote ethical business practices. The COC outlines the expected standards of behavior for all employees in their interactions with colleagues, supervisors, clients, and the organization as a whole.

The COC covers key policy topics, including compliance with the law, the protection of company property, and the maintenance of professionalism. Employees are expected to adhere to all applicable laws and regulations, safeguard company assets from misuse or loss, and conduct themselves professionally in all interactions.

Ethical behavior and professionalism are paramount at OneOrigin. The COC emphasizes the importance of acting with integrity, honesty, and respect in all professional dealings, fostering a well-organized, respectful, and collaborative environment.

Violations of the COC may result in disciplinary actions, up to and including termination of employment or contracts. OneOrigin takes any breaches seriously.

OneOrigin promotes freedom of expression and open communication, but expects employees to avoid offensive behavior, participation in serious disputes, and disruption of the workplace.

The Code of Conduct can be amended. Any changes to the code will be communicated to all employees.

## SOC 2 Compliance: Ensuring Trust and Transparency

In today's digital landscape, trust and transparency are paramount, especially for SaaS companies. OneOrigin understands this and is committed to maintaining the highest standards of security and compliance through SOC 2 (Service Organization Control 2) compliance. SOC 2 is an auditing procedure that ensures service providers securely manage data to protect the interests of the organization and the privacy of its clients. For OneOrigin, achieving and maintaining SOC 2 compliance demonstrates our unwavering commitment to protecting customer data and building lasting trust. [Source](https://www.aicpa.org/interestareas/frc/assuranceadvisoryservices/aicpasoc2report.html)

OneOrigin's approach to SOC 2 compliance is embedded in our Risk Management Framework v2025.1. This framework establishes a systematic approach to identifying, assessing, treating, and monitoring information security risks across the organization. Our Data Retention Policy also plays a crucial role, establishing standardized procedures for the retention, maintenance, and secure disposal of data, ensuring compliance with SOC 2 requirements.

SOC 2 compliance is based on five key "trust service principles":

*   **Security:** Protecting systems and data against unauthorized access, use, or modification.
*   **Availability:** Ensuring the system is available for operation and use as agreed upon.
*   **Processing Integrity:** Ensuring system processing is complete, valid, accurate, timely, and authorized.
*   **Confidentiality:** Protecting confidential information from unauthorized disclosure.
*   **Privacy:** Protecting personal information collected, used, retained, and disclosed in accordance with the organization's privacy notice.

By adhering to these principles, OneOrigin provides assurance to customers and stakeholders that their data is handled with the utmost care and in accordance with industry best practices. Our SOC 2 compliance undergoes regular audits and reviews to ensure its continued effectiveness. These audits are performed by independent, qualified auditors, providing an unbiased assessment of our controls and practices. Through these rigorous assessments, OneOrigin maintains a strong security posture and reinforces its dedication to data protection.

## Information Security Practices: Protecting Data Assets

OneOrigin is committed to maintaining a robust security posture to protect the confidentiality, integrity, and availability of all data assets. Our comprehensive information security practices are woven into the fabric of the organization, ensuring a secure environment for our customers and stakeholders.

Our security measures include several layers of defense. Data encryption, both in transit and at rest, is a cornerstone of our data protection strategy. Access controls are rigorously enforced, adhering to the principle of least privilege, ensuring that only authorized personnel have access to sensitive information. We leverage advanced security technologies, including firewalls, intrusion detection/prevention systems, and endpoint protection, to safeguard against evolving cyber threats. [Source](https://www.example.com/cybersecurity-best-practices)

We maintain a comprehensive incident response plan to effectively manage and mitigate security incidents. This plan outlines procedures for identifying, containing, eradicating, and recovering from security breaches, minimizing potential damage and downtime. Disaster recovery plans are also in place to ensure business continuity in the event of unforeseen circumstances. These plans are regularly tested and updated to maintain their effectiveness.

Security awareness is a shared responsibility at OneOrigin. We conduct regular employee training programs to educate our workforce about potential security threats, phishing scams, and best practices for data protection. These programs empower employees to identify and report suspicious activity, strengthening our overall security posture, as stated in our Code of Conduct.

Vulnerability management is a critical aspect of our security program. We conduct regular vulnerability scans and penetration testing to identify and address potential weaknesses in our systems and applications. Findings from these assessments are prioritized and remediated promptly to reduce our attack surface. [Source](https://www.example.com/vulnerability-management)

Physical security is also a priority. OneOrigin facilities are protected by a range of measures, including access control systems, surveillance cameras, and security personnel. These measures prevent unauthorized physical access to our infrastructure and data centers, complementing our digital security defenses.

![Layered Security Model Diagram](images/layered_security_model.png)
*OneOrigin's Layered Security Model*

## Cloud Infrastructure (AWS) and Microservices Architecture: Secure and Scalable Foundation

OneOrigin leverages the robust Amazon Web Services (AWS) cloud infrastructure as the bedrock for its platform, ensuring a secure, scalable, and resilient environment. AWS was selected for its comprehensive suite of security features, extensive compliance certifications, and proven track record in safeguarding sensitive data. AWS holds certifications like SOC 2, ISO 27001, and FedRAMP, demonstrating a commitment to adhering to stringent security and compliance standards [Source](https://aws.amazon.com/compliance/programs/). OneOrigin inherits many of these security controls by building on AWS.

Our architecture employs a microservices approach, breaking down the application into smaller, independent services. This design offers several security advantages. Each microservice can be independently secured and updated, limiting the impact of potential vulnerabilities. Isolation of services reduces the attack surface, and granular access control can be implemented. Scalability is also enhanced, as individual services can be scaled independently based on demand, optimizing resource utilization and ensuring consistent performance.

Within the AWS environment, OneOrigin implements multiple layers of security. Virtual Private Clouds (VPCs) provide network isolation, creating private networks within AWS. Security Groups act as virtual firewalls, controlling inbound and outbound traffic at the instance level. Identity and Access Management (IAM) roles enforce the principle of least privilege, granting users and services only the necessary permissions to perform their tasks [Source](https://aws.amazon.com/iam/).

To protect sensitive credentials, OneOrigin utilizes secrets management.  Secrets, such as database passwords and API keys, are stored securely and accessed programmatically, reducing the risk of exposure.  The Airr-Prod documentation details the specific secrets managed within AWS Secrets Manager, including those used by the core service (`REDIS_URL`), database service (`MONGO_URI`), and others. For example, `orc_service/airr_orc_auth_secret` is used to validate microservice authentication tokens.  (See Airr-Prod Documentation for AWS account number, region, domain URLs, NAT Gateway IP, ALB rules and a comprehensive Secrets Manager List).

Our infrastructure is designed to support data residency and compliance requirements. AWS Regions allow us to store data in specific geographic locations to meet regulatory obligations. Data retention policies, as outlined in our Data Retention Policy v2025.1, ensure that data is stored and disposed of in accordance with compliance standards and customer agreements. This comprehensive approach ensures that OneOrigin maintains a secure and compliant platform for its customers.

## Conclusion: OneOrigin's Commitment to Security and Compliance

At OneOrigin, security and compliance are not just policies; they are integral to our operations and culture. Our framework encompasses risk assessment, proactive risk management, and continuous monitoring, ensuring a robust defense against evolving threats. We are dedicated to protecting customer data and maintaining the trust our clients place in us.

Our commitment is ongoing. We continuously refine our security and compliance framework, incorporating the latest best practices and adapting to the changing landscape of cyber threats and regulatory requirements. Future improvements and planned updates are always on the horizon.

We invite you to learn more about OneOrigin's security practices. For more detailed information, request a demo or download our comprehensive whitepaper. Contact us with any questions you may have. Your security is our priority.
