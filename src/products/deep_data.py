"""Deep reference architecture for the data products: watsonx.data, watsonx.data integration,
watsonx.data intelligence, Master Data Management, Content Cortex and Envizi."""
from prod_common import C, N, L, T

DEEP = {}
SWHBR = ("IBM Software Hub online backup and restore with IBM Fusion, IBM Docs", "https://www.ibm.com/docs/SSNFH6_5.4.x/hub/admin/online_bar_fusion_spp.html")

# ================================================================== watsonx.data
DEEP["wxdata"] = dict(
    src={"wxdsaas": ("IBM watsonx.data SaaS documentation", "https://www.ibm.com/docs/en/watsonxdata/saas"), "swhbr": SWHBR},
    extra={
        "wd_a_presto": [
            C("wd_z_coord", "Coordinator", "parse, plan, schedule", "Plans each query and schedules splits on workers."),
            C("wd_z_work", "Workers", "scan, join, aggregate", "Read Parquet and ORC files from object storage in parallel."),
            C("wd_z_velox", "Presto C++ (Velox)", "native execution", "Vectorised native engine for faster scans and joins."),
            C("wd_z_opt", "Query optimizer", "cost based", "Rewrites queries for better plans on complex SQL."),
            C("wd_z_conn", "Catalog connectors", "Iceberg, Hive, Db2, more", "Each catalog attaches a connector so one query can join several sources."),
        ],
        "wd_a_spark": [
            C("wd_z_sapp", "Spark applications", "batch and ingestion", "Submitted through the API or notebooks to run ingestion, transformation and table maintenance."),
            C("wd_z_maint", "Table maintenance", "compaction, snapshots", "Compact small files and expire old Iceberg snapshots."),
        ],
        "wd_s_cat": [
            C("wd_z_hms", "Hive Metastore compatible service", "engines", "Engines read table locations and schemas."),
            C("wd_z_snap", "Iceberg snapshots", "time travel", "Every write is a snapshot; queries can read earlier versions."),
        ],
        "wd_s_acc": [
            C("wd_z_pol", "Data access policies", "row and column", "Policies decide which users see which rows and columns, enforced in the engines."),
            C("wd_z_dpr", "Data protection rules", "from watsonx.data intelligence", "Masking rules defined in the catalog are applied at query time."),
        ],
        "wd_d_obj": [
            C("wd_z_bkt", "Registered buckets", "IBM COS, S3, ADLS, GCS, Ceph", "Each bucket is registered with credentials and attached to catalogs."),
            C("wd_z_files", "Parquet, ORC, Avro files", "columnar", "Data files referenced by table metadata."),
        ],
    },
    ref=dict(nodes=[
        N("x_bi", "users", 0.5, "Analysts and BI", "SQL, JDBC", "wd_u_sql"),
        N("x_de", "users", 2, "Data engineers", "Spark, notebooks", "wd_u_spark"),
        N("x_ag", "users", 3.5, "AI agents and RAG", "SQL and vectors", None),
        N("x_adm", "users", 5, "Admins", "console", "wd_u_web"),
        N("x_con", "edge", 4.5, "Web console and API", "infrastructure manager", "wd_u_web"),
        N("x_gw", "edge", 1.25, "Engine endpoints", "JDBC, REST", None),
        N("x_mds", "ctl", 1, "Metadata service", "Iceberg REST, HMS", "wd_s_cat"),
        N("x_acc", "ctl", 2.5, "Access control", "policies, masking", "wd_s_acc"),
        N("x_intel", "ctl", 4, "watsonx.data intelligence", "catalog, rules", None),
        N("x_presto", "run", 0.5, "Presto engines", "Java and C++", "wd_a_presto"),
        N("x_spark", "run", 2, "Spark engines", "ingest, maintain", "wd_a_spark"),
        N("x_milvus", "run", 3.5, "Milvus", "vectors", "wd_a_milvus"),
        N("x_ext", "run", 5, "Db2 and Netezza", "external engines", "wd_a_ext"),
        N("x_ice", "state", 1, "Iceberg tables", "open formats", "wd_d_fmt"),
        N("x_obj", "state", 2.5, "Object storage", "S3 compatible", "wd_d_obj"),
        N("x_kafka", "plat", 0.5, "Confluent Tableflow", "topics as tables", "wd_s_tf"),
        N("x_ocp", "plat", 3, "OpenShift via Software Hub", "or SaaS", "wd_p_ocp"),
    ], links=[
        L("x_bi", "x_gw", "SQL"), L("x_de", "x_spark", "submit job"), L("x_ag", "x_gw", "text-to-SQL"), L("x_ag", "x_milvus", "vector search"),
        L("x_adm", "x_con", "manage", "ctl"), L("x_gw", "x_presto", "route query"), L("x_presto", "x_mds", "table metadata", "ctl"),
        L("x_spark", "x_mds", "commit snapshot", "ctl"), L("x_acc", "x_presto", "enforce policy", "ctl"), L("x_intel", "x_acc", "protection rules", "ctl"),
        L("x_presto", "x_ice", "read files"), L("x_spark", "x_ice", "write files"), L("x_ice", "x_obj", "Parquet in buckets"),
        L("x_presto", "x_ext", "federate"), L("x_kafka", "x_ice", "Iceberg tables"), L("x_con", "x_mds", "catalogs", "ctl"), L("x_milvus", "x_ocp", "runs on"),
    ]),
    planes=[
        ("Control plane", "The console and API provision engines, register buckets and catalogs; the metadata service is the Iceberg REST and Hive-compatible catalog; access control and data protection rules decide what each user sees."),
        ("Data plane", "Presto (Java and C++) and Spark engines read and write open-format files directly in object storage; Milvus serves vectors; external engines are federated."),
        ("Storage", "Data stays in the customer's object storage as Iceberg tables with Parquet files, so other engines can share it without copies."),
    ],
    dec=[
        ("Which table format?", "Apache Iceberg for new tables.", "Open, snapshot-based and supported by every major engine, including Confluent Tableflow."),
        ("Presto or Spark?", "Presto for interactive SQL and BI; Spark for ingestion, heavy transformation and table maintenance.", "Each engine fits its workload; both share the same tables."),
        ("Move the warehouse?", "Offload cold and exploratory workloads first; keep the warehouse for workloads that need it.", "Cost falls quickly without a risky migration."),
    ],
    topo=[
        T("SaaS on IBM Cloud or AWS", "Most deployments", "Engines and metadata run as a service; buckets are the customer's own.",
          "Service-managed", "Zero for data in object storage",
          [("IBM SaaS", ["Engines", "Metadata service"]), ("Customer cloud account", ["Object storage buckets"])],
          "Engines read buckets directly", src=["wxdsaas"]),
        T("Software Hub on premises", "Data stays on site", "watsonx.data on OpenShift with on-premises S3 such as Ceph or IBM Storage.",
          "Hours", "Backup interval for metadata",
          [("Cluster", ["Engines", "Metadata service"]), ("Storage", ["S3-compatible object storage"])],
          "Software Hub backup and storage replication", src=["wxdinst", "swhbr"]),
    ],
    ha=[
        ("Presto engines", "Several workers; coordinator restarted on failure.", "Stateless.", "Recreate engines in DR."),
        ("Spark", "Applications retried.", "Job definitions in Git.", "Rerun."),
        ("Metadata service", "Replicated pods and database.", "Metadata database backups.", "Restore metadata; data already replicated."),
        ("Object storage", "Provider durability.", "Bucket versioning.", "Cross-region bucket replication."),
    ],
    sec=[
        ("Identity and access", "Platform IAM; access policies on catalogs, schemas, tables, rows and columns.", "wxd"),
        ("Data protection", "Masking rules from watsonx.data intelligence applied at query time; encrypted buckets.", None),
        ("Network", "Private endpoints to buckets; TLS for JDBC and REST.", None),
        ("Secrets and keys", "Bucket credentials stored in the service, keys in the cloud KMS.", None),
        ("Audit and compliance", "Query history and audit events.", None),
        ("Platform and supply chain", "Apply the 2.4.0 security fixes and patches as published.", "wxdsb"),
    ],
    ints=[
        ("in", "BI and SQL clients", "JDBC, Presto CLI, REST", "API key or token", "Queries"),
        ("in", "Spark jobs and notebooks", "Spark API", "API key", "Ingestion and transformation"),
        ("both", "Other engines", "Iceberg REST catalog", "Token", "Share tables"),
        ("in", "IBM Confluent", "Tableflow Iceberg tables", "Catalog integration", "Streams as tables"),
        ("both", "watsonx.data intelligence", "Catalog and policy APIs", "Service credentials", "Governance"),
    ],
    ops=[
        ("Engines", "Size and pause engines per workload to control cost."),
        ("Table maintenance", "Schedule compaction and snapshot expiry."),
        ("Monitoring", "Query times and engine use in the console."),
        ("Install", "SaaS, or Software Hub 5.4 with the watsonx.data service."),
    ],
)

# ================================================================== watsonx.data integration
DEEP["wxdint"] = dict(
    src={},
    extra={
        "di_a_ds": [
            C("di_z_flow", "Flows", "visual or code", "Source, transform and target stages designed visually, in Python or with agents."),
            C("di_z_par", "Parallel engine", "partitioned", "Runs stages in parallel across partitions."),
            C("di_z_push", "ELT pushdown", "SQL in the target", "Pushes transformations into the target database."),
        ],
        "di_a_rep": [
            C("di_z_cdc", "Log-based capture", "low impact", "Reads database logs and replicates changes continuously."),
            C("di_z_apply", "Apply", "targets", "Applies changes to warehouses, lakehouses and Kafka."),
        ],
        "di_a_udi": [
            C("di_z_parse", "Parse and chunk", "documents", "Extracts text and structure from documents."),
            C("di_z_embed", "Embed", "vectors", "Creates embeddings for retrieval."),
        ],
        "di_o_remote": [
            C("di_z_re", "Remote engine", "container", "Runs flows next to the data in a customer network; only metadata goes back."),
        ],
    },
    traces=[{"id": "di_t_cdc", "n": "Changes in an operations database reach the lakehouse",
             "steps": [("di_z_cdc", "Log-based capture reads committed changes."),
                       ("di_o_remote", "A remote engine in the data centre processes them."),
                       ("di_a_str", "A streaming pipeline cleans and shapes them."),
                       ("di_d_tgt", "They land as Iceberg tables in watsonx.data."),
                       ("di_a_obs", "Observability checks freshness and volume.")]}],
    ref=dict(nodes=[
        N("i_eng", "users", 1, "Data engineers", "visual, code, agents", "di_u_eng"),
        N("i_ag", "users", 3.5, "AI agents", "build pipelines", None),
        N("i_ui", "edge", 2.25, "Design console", "SaaS or Software Hub", "di_s_ctl"),
        N("i_ctl", "ctl", 1.25, "Control plane", "design, schedule", "di_s_ctl"),
        N("i_obs", "ctl", 3.5, "Data observability", "freshness, quality", "di_a_obs"),
        N("i_ds", "run", 0.5, "Batch ETL/ELT", "DataStage", "di_a_ds"),
        N("i_rep", "run", 2, "Replication", "CDC", "di_a_rep"),
        N("i_str", "run", 3.5, "Streaming", "continuous", "di_a_str"),
        N("i_udi", "run", 5, "Unstructured", "text, vectors", "di_a_udi"),
        N("i_re", "state", 1.25, "Remote engines", "next to data", "di_o_remote"),
        N("i_src", "plat", 0.5, "Sources", "databases, files, SaaS", None),
        N("i_tgt", "plat", 3, "Targets", "watsonx.data, warehouses", "di_d_tgt"),
        N("i_vec", "plat", 5, "Vector stores", "Milvus", None),
    ], links=[
        L("i_eng", "i_ui", "design"), L("i_ag", "i_ui", "generate flows", "ctl"), L("i_ui", "i_ctl", "save, run", "ctl"),
        L("i_ctl", "i_re", "dispatch", "ctl"), L("i_ctl", "i_ds", "run job", "ctl"), L("i_src", "i_rep", "change logs"),
        L("i_src", "i_ds", "extract"), L("i_ds", "i_tgt", "load"), L("i_rep", "i_tgt", "apply"), L("i_str", "i_tgt", "stream"),
        L("i_udi", "i_vec", "embeddings"), L("i_tgt", "i_obs", "metrics", "obs"), L("i_re", "i_src", "local access"),
    ]),
    planes=[
        ("Control plane", "Design, scheduling and monitoring in one console (SaaS or Software Hub); agents can generate pipelines."),
        ("Data plane", "Batch, replication, streaming and unstructured pipelines run on managed or remote engines; data moves source to target without passing through the control plane."),
        ("Observability", "Freshness, volume and quality are checked on every target."),
    ],
    dec=[
        ("Where do engines run?", "Remote engines next to the data for on-premises sources; managed engines for cloud sources.", "Cuts egress and keeps data in its network."),
        ("Batch or CDC?", "CDC for operational tables that change often; batch for large daily loads.", "Fresher data without heavy extracts."),
        ("ETL or ELT?", "ELT pushdown into capable targets; ETL where transformations are complex or targets are weak.", "Uses the target's compute."),
    ],
    topo=[
        T("SaaS control plane, remote engines", "Hybrid", "Design in SaaS; engines in each data centre.", "Engines keep running", "Not applicable",
          [("IBM SaaS", ["Control plane"]), ("Data centre", ["Remote engines", "Sources"])], "Outbound TLS from engines", src=["dint"]),
        T("Software Hub", "On premises", "Everything on OpenShift.", "Hours", "Backup interval",
          [("Cluster", ["Control plane", "Engines"])], "Software Hub backup", src=["swh54"]),
    ],
    ha=[
        ("Control plane", "Service-managed or replicated pods.", "Backup.", "Restore."),
        ("Engines", "Several engine instances.", "Flows in Git.", "Run in DR."),
        ("Replication", "Bookmarks persisted.", "Restart from bookmark.", "Resume in DR."),
        ("Observability", "Replicated.", "Metrics retained.", "Rebuilt."),
    ],
    sec=[
        ("Identity and access", "Platform IAM and project roles.", None),
        ("Network", "Remote engines connect outbound only.", None),
        ("Data protection", "Data stays in the engine's network; encryption in transit.", None),
        ("Secrets and keys", "Connection credentials in vaults.", None),
        ("Audit and compliance", "Job runs and lineage recorded.", None),
    ],
    ints=[
        ("in", "Databases", "JDBC, log capture", "Credentials", "Sources"),
        ("in", "Files and SaaS", "Connectors", "Credentials", "Sources"),
        ("out", "watsonx.data and warehouses", "Iceberg, JDBC", "Credentials", "Targets"),
        ("out", "Kafka", "Kafka protocol", "SASL", "Change streams"),
        ("out", "watsonx.data intelligence", "Lineage APIs", "Service", "Lineage"),
    ],
    ops=[
        ("Scheduling", "Schedules and triggers per flow."),
        ("Monitoring", "Run status and data observability alerts."),
        ("Capacity", "Engine size by volume and parallelism."),
        ("Release", "Flows in Git through pipelines."),
    ],
)

# ================================================================== watsonx.data intelligence
DEEP["wxdintel"] = dict(
    src={},
    extra={
        "dl_a_cat": [
            C("dl_z_assets", "Data assets", "tables, files, reports", "Imported metadata with owners, tags and quality."),
            C("dl_z_gloss", "Business glossary", "terms", "Business terms linked to data."),
            C("dl_z_enrich", "AI enrichment", "classify, describe", "Classifies columns and writes descriptions."),
        ],
        "dl_a_dq": [C("dl_z_rule", "Quality rules", "checks", "Rules and scores on data assets.")],
        "dl_a_lin": [C("dl_z_lin", "Lineage graph", "systems to reports", "Technical and business lineage.")],
        "dl_a_dp": [C("dl_z_prod", "Data products", "contracts", "Packaged data with contracts and access requests.")],
    },
    traces=[{"id": "dl_t_req", "n": "An analyst finds and requests a data product",
             "steps": [("dl_u_stew", "The analyst searches the catalog."),
                       ("dl_z_prod", "A data product with a contract fits."),
                       ("dl_s_prot", "Masking rules apply to personal data."),
                       ("dl_d_meta", "The access grant is recorded.")]}],
    ref=dict(nodes=[
        N("t_stew", "users", 1, "Stewards and consumers", "catalog UI", "dl_u_stew"),
        N("t_ag", "users", 3.5, "AI agents", "MCP server", "dl_u_agent"),
        N("t_ui", "edge", 2.25, "Catalog and APIs", "UI, REST, MCP", None),
        N("t_rules", "ctl", 1, "Data protection rules", "mask, filter", "dl_s_prot"),
        N("t_gloss", "ctl", 3, "Glossary and policies", "terms", "dl_z_gloss"),
        N("t_cat", "run", 0.5, "Knowledge Catalog", "assets", "dl_a_cat"),
        N("t_dq", "run", 2, "Data quality", "rules, scores", "dl_a_dq"),
        N("t_lin", "run", 3.5, "Lineage", "graph", "dl_a_lin"),
        N("t_dp", "run", 5, "Data Product Hub", "contracts", "dl_a_dp"),
        N("t_meta", "state", 2.25, "Metadata repository", "catalog store", "dl_d_meta"),
        N("t_src", "plat", 1, "Data sources", "databases, lakehouse", None),
        N("t_wxd", "plat", 3.5, "watsonx.data", "enforcement", None),
    ], links=[
        L("t_stew", "t_ui", "search, request"), L("t_ag", "t_ui", "find data"), L("t_ui", "t_cat", "browse"),
        L("t_src", "t_cat", "import metadata"), L("t_cat", "t_dq", "profile"), L("t_cat", "t_lin", "lineage"),
        L("t_cat", "t_meta", "store"), L("t_rules", "t_wxd", "enforce", "ctl"), L("t_gloss", "t_cat", "classify", "ctl"),
        L("t_dp", "t_meta", "contracts"), L("t_ui", "t_dp", "subscribe"), L("t_dq", "t_meta", "scores"),
    ]),
    planes=[
        ("Control plane", "Glossary, classifications and data protection rules define meaning and access."),
        ("Data plane", "Catalog, quality, lineage and data products work on metadata; enforcement happens in the engines such as watsonx.data."),
        ("Metadata store", "All metadata, scores and contracts live in the repository."),
    ],
    dec=[
        ("Catalog everything?", "Start with the data products that agents and reports use most.", "Value early without boiling the ocean."),
        ("Where to enforce masking?", "In the engines through data protection rules.", "One rule, applied everywhere."),
        ("How do agents find data?", "Through the MCP server with the catalog's permissions.", "Agents see only what they may use."),
    ],
    topo=[
        T("SaaS", "Most deployments", "Catalog as a service connecting to sources.", "Service-managed", "Service-managed",
          [("IBM SaaS", ["Catalog services"]), ("Sources", ["Metadata import connectors"])], "HTTPS", src=["dintel"]),
        T("Software Hub", "On premises", "On OpenShift.", "Hours", "Backup interval",
          [("Cluster", ["Catalog services", "Metadata repository"])], "Backup", src=["swh54"]),
    ],
    ha=[
        ("Catalog services", "Replicas.", "Backup.", "Restore."),
        ("Metadata repository", "Replicas.", "Backup.", "Restore."),
        ("Quality jobs", "Retry.", "Definitions saved.", "Rerun."),
        ("MCP server", "Replicas.", "Config.", "Redeploy."),
    ],
    sec=[
        ("Identity and access", "Catalog roles and collaborators.", None),
        ("Data protection", "Data protection rules mask or filter at query time.", None),
        ("Audit and compliance", "Access requests and grants recorded.", None),
        ("AI and agents", "Agents use the MCP server with permissions.", None),
        ("Network", "Connectors over TLS.", None),
    ],
    ints=[
        ("in", "Data sources", "Metadata import connectors", "Credentials", "Metadata"),
        ("out", "watsonx.data", "Policy APIs", "Service", "Enforcement"),
        ("in", "AI agents", "MCP", "Token", "Data discovery"),
        ("in", "Users", "Web UI, REST", "SSO", "Search and request"),
        ("in", "Integration tools", "Lineage APIs", "Service", "Lineage"),
    ],
    ops=[
        ("Onboarding", "Import metadata per source; assign owners."),
        ("Quality", "Schedule quality rules."),
        ("Governance", "Review data products and contracts."),
        ("Install", "SaaS or Software Hub 5.4."),
    ],
)

# ================================================================== Master Data Management
DEEP["mdm"] = dict(
    src={},
    extra={
        "md_a_match": [
            C("md_z_std", "Standardise", "names, addresses", "Normalises values before comparing."),
            C("md_z_bucket", "Bucket", "candidates", "Finds likely matches efficiently."),
            C("md_z_cmp", "Compare and score", "weights", "Scores each pair and links above threshold."),
        ],
        "md_a_model": [C("md_z_ent", "Entities and records", "golden view", "Records from sources linked into entities with a composite view.")],
        "md_s_api": [C("md_z_evt", "Change events", "publish", "Entity changes published to subscribers.")],
    },
    traces=[{"id": "md_t_load", "n": "A new customer record joins an existing entity",
             "steps": [("md_s_api", "A source system sends a new record."),
                       ("md_z_std", "Values are standardised."),
                       ("md_z_cmp", "Matching scores it against candidates."),
                       ("md_z_ent", "It is linked to the existing entity."),
                       ("md_z_evt", "A change event goes to subscribers.")]}],
    ref=dict(nodes=[
        N("m_st", "users", 1, "Data stewards", "tasks", "md_u_stew"),
        N("m_src", "users", 3.5, "Source systems", "records", None),
        N("m_api", "edge", 2.25, "Entity API", "REST", "md_s_api"),
        N("m_cfg", "ctl", 1, "Matching config", "algorithms", "md_a_model"),
        N("m_task", "ctl", 3.5, "Steward tasks", "potential matches", "md_u_stew"),
        N("m_match", "run", 1.25, "Matching engine", "probabilistic", "md_a_match"),
        N("m_ent", "run", 3, "Entity service", "golden view", "md_z_ent"),
        N("m_db", "state", 2.25, "Master data store", "records, entities", "md_d_store"),
        N("m_sub", "plat", 3.5, "Subscribers", "apps, catalog", None),
    ], links=[
        L("m_src", "m_api", "records"), L("m_st", "m_task", "resolve"), L("m_api", "m_match", "match"),
        L("m_cfg", "m_match", "tune", "ctl"), L("m_match", "m_ent", "link"), L("m_ent", "m_db", "store"),
        L("m_match", "m_task", "uncertain pairs"), L("m_ent", "m_sub", "change events", "obs"), L("m_api", "m_ent", "query entity"),
    ]),
    planes=[
        ("Control plane", "The data model and matching algorithms decide how records become entities."),
        ("Data plane", "Records arrive through the API or bulk loads, are matched and linked; stewards resolve uncertain matches."),
        ("Master store", "Records and entities with history; changes published to subscribers."),
    ],
    dec=[
        ("Which domain first?", "Start with the domain that most systems share (for example customer or supplier).", "Fastest visible value."),
        ("Registry or centralised?", "Registry-style linking first; centralise only where sources agree.", "Less disruption to source systems."),
        ("Who resolves conflicts?", "Named stewards per domain.", "Accountability for data quality."),
    ],
    topo=[
        T("SaaS", "Most deployments", "Service on IBM Cloud.", "Service-managed", "Service-managed",
          [("IBM SaaS", ["Matching and entity services"])], "HTTPS", src=["mdm"]),
        T("Software Hub", "On premises", "On OpenShift.", "Hours", "Backup interval",
          [("Cluster", ["MDM service", "Data store"])], "Backup", src=["swh54"]),
    ],
    ha=[
        ("Matching engine", "Replicas.", "Config backup.", "Restore."),
        ("Entity API", "Replicas.", "n/a", "Redeploy."),
        ("Data store", "Replicas.", "Backup.", "Restore."),
        ("Steward tasks", "Stored with data.", "Backup.", "Restore."),
    ],
    sec=[
        ("Identity and access", "Platform roles for stewards and API users.", None),
        ("Data protection", "Personal data protected and masked for non-stewards.", None),
        ("Audit and compliance", "Every link and unlink recorded.", None),
        ("Network", "API over TLS.", None),
        ("Secrets and keys", "Credentials per source.", None),
    ],
    ints=[
        ("in", "Source systems", "REST, bulk load", "API key", "Records"),
        ("out", "Subscribers", "Events", "Service", "Changes"),
        ("in", "Applications", "REST", "API key", "Entity lookups"),
        ("out", "Catalog", "Metadata", "Service", "Governance"),
        ("in", "Stewards", "UI", "SSO", "Resolution"),
    ],
    ops=[
        ("Tuning", "Tune matching with sample data and steward feedback."),
        ("Loads", "Bulk load first, then incremental."),
        ("Monitoring", "Task queues and match rates."),
        ("Install", "SaaS or Software Hub."),
    ],
)

# ================================================================== Envizi
DEEP["envizi"] = dict(
    src={},
    extra={
        "ev_s_conn": [
            C("ev_z_util", "Utility and meter data", "bills, interval data", "Energy, water and waste data from suppliers and meters."),
            C("ev_z_fuel", "Fuel and fleet data", "aviation, road", "Fuel purchases and consumption for scope 1."),
            C("ev_z_upl", "Templates and uploads", "spreadsheets", "Structured templates for data without a connector."),
            C("ev_z_api", "APIs", "integrations", "Data from ERP and other systems."),
        ],
        "ev_a_calc": [
            C("ev_z_fact", "Emission factors", "libraries", "Factor libraries applied by location and activity."),
            C("ev_z_audit", "Audit trail", "per value", "Every reported value traces back to its source and factor."),
        ],
    },
    traces=[{"id": "ev_t_fuel", "n": "Monthly fuel data becomes a scope 1 figure",
             "steps": [("ev_z_fuel", "Fuel uplift data arrives from the fuel system."),
                       ("ev_z_fact", "The right emission factor is applied."),
                       ("ev_a_calc", "Scope 1 emissions are calculated."),
                       ("ev_a_rep", "They appear in the CSRD report with the audit trail.")]}],
    ref=dict(nodes=[
        N("e_sus", "users", 1, "Sustainability teams", "reports", "ev_u_sus"),
        N("e_aud", "users", 3.5, "Auditors", "assurance", None),
        N("e_ui", "edge", 2.25, "Envizi web", "SaaS", None),
        N("e_fac", "ctl", 1, "Emission factors", "libraries", "ev_z_fact"),
        N("e_tgt", "ctl", 3.5, "Targets", "goals", "ev_a_tgt"),
        N("e_conn", "run", 0.5, "Data collection", "connectors, uploads", "ev_s_conn"),
        N("e_calc", "run", 2, "Emissions calculation", "scopes 1, 2, 3", "ev_a_calc"),
        N("e_rep", "run", 3.5, "Reporting", "GHG Protocol, CSRD", "ev_a_rep"),
        N("e_db", "state", 2, "ESG data store", "per tenant", "ev_d_store"),
        N("e_src", "plat", 0.5, "Utilities, ERP, fuel", "sources", None),
        N("e_mx", "plat", 3, "Maximo and IoT", "energy use", None),
    ], links=[
        L("e_sus", "e_ui", "analyse"), L("e_aud", "e_ui", "review evidence"), L("e_ui", "e_rep", "reports"),
        L("e_src", "e_conn", "data feeds"), L("e_mx", "e_conn", "asset energy"), L("e_conn", "e_db", "store"),
        L("e_db", "e_calc", "activity data"), L("e_fac", "e_calc", "apply factors", "ctl"), L("e_calc", "e_rep", "results"),
        L("e_tgt", "e_rep", "track", "ctl"),
    ]),
    planes=[
        ("Control plane", "Emission factor libraries, organisation hierarchy and targets configure how data is calculated and reported."),
        ("Data plane", "Connectors and uploads bring activity data; calculation applies factors; reports produce disclosures."),
        ("Data store", "Per-tenant ESG data with an audit trail from source to report."),
    ],
    dec=[
        ("Manual uploads or connectors?", "Connectors for high-volume sources such as utilities and fuel; templates for the rest.", "Less effort and fewer errors each month."),
        ("Link to operations?", "Feed asset energy from Maximo and IoT where meters exist.", "Gives site and asset level insight."),
        ("Which frameworks?", "Report against GHG Protocol and the disclosure framework the company is subject to, such as CSRD.", "One data set, several reports."),
    ],
    topo=[
        T("SaaS", "Only option", "IBM runs Envizi as a multitenant service.", "Service-managed", "Service-managed",
          [("IBM SaaS region", ["Envizi tenant"]), ("Customer", ["Data sources"])], "HTTPS uploads and APIs", src=["envizi"]),
        T("SaaS with integration layer", "Many sources", "An integration platform collects and shapes data before sending it.", "Service-managed", "Integration retries",
          [("Customer", ["Integration flows"]), ("IBM SaaS", ["Envizi"])], "APIs and file transfer"),
    ],
    ha=[
        ("Envizi service", "IBM-managed.", "Service-managed.", "Service-managed."),
        ("Data collection", "Retried.", "Source files kept.", "Reload."),
        ("Reports", "Generated on demand.", "Exported copies.", "Regenerate."),
        ("Factors", "Versioned.", "Service-managed.", "Service-managed."),
    ],
    sec=[
        ("Identity and access", "SSO and roles per site or business unit.", None),
        ("Data protection", "Tenant isolation in the SaaS.", None),
        ("Audit and compliance", "Audit trail from report to source supports assurance.", None),
        ("Network", "TLS for uploads and APIs.", None),
        ("Secrets and keys", "API credentials per integration.", None),
    ],
    ints=[
        ("in", "Utilities and meters", "Connectors, files", "Credentials", "Energy data"),
        ("in", "ERP and fuel systems", "APIs, files", "API keys", "Activity data"),
        ("in", "Maximo and IoT", "APIs", "API keys", "Asset energy"),
        ("out", "Reporting", "Exports", "SSO", "Disclosures"),
        ("in", "Users", "Web", "SSO", "Analysis"),
    ],
    ops=[
        ("Monthly close", "Collect, validate and lock data each month."),
        ("Factors", "Review factor updates yearly."),
        ("Assurance", "Prepare evidence packs for auditors."),
        ("Onboarding", "Set up the organisation hierarchy first."),
    ],
)

# ================================================================== IBM Content Cortex
DEEP["contentcortex"] = dict(
    src={},
    extra={
        "cx_a_os": [
            C("cx_z_doc", "Documents and versions", "content elements", "Documents with versions, content elements and properties."),
            C("cx_z_class", "Classes and properties", "metadata model", "Document and folder classes define metadata and behaviour."),
            C("cx_z_fold", "Folders", "filing", "Documents filed in folders; one document can be filed in several."),
        ],
        "cx_a_sa": [
            C("cx_z_s3", "Object storage areas", "S3 compatible", "Content stored in S3 buckets, including immutable buckets for retention."),
            C("cx_z_file", "File storage areas", "shared volumes", "Content on shared file systems."),
            C("cx_z_pol", "Storage policies", "placement", "Decide which area holds each class of content."),
        ],
        "cx_s_search": [
            C("cx_z_idx", "Full-text index", "OpenSearch", "Text extracted and indexed for search."),
            C("cx_z_vec", "Vector index", "semantic search", "Embeddings for semantic search and cited answers."),
        ],
        "cx_d_db": [
            C("cx_z_gcd", "Global configuration database", "domain", "Holds the domain configuration."),
            C("cx_z_osdb", "Object store databases", "one per object store", "Metadata for each object store."),
            C("cx_z_icn", "Navigator database", "desktops", "Navigator configuration."),
        ],
    },
    traces=[],
    ref=dict(nodes=[
        N("y_usr", "users", 0.5, "Knowledge workers", "Navigator, Outlook", "cx_u_nav"),
        N("y_ag", "users", 2.25, "External AI agents", "Remote MCP, OAuth", "cx_u_agent"),
        N("y_app", "users", 4, "Applications", "GraphQL, CMIS, Java", None),
        N("y_nav", "edge", 0.5, "Content Navigator", "UI, Core Agent", "cx_u_nav"),
        N("y_mcp", "edge", 2.25, "MCP server", "Reasoning service", "cx_s_mcp"),
        N("y_api", "edge", 4, "Content APIs", "GraphQL, CMIS", "cx_s_api"),
        N("y_ops", "ctl", 0.5, "Operators", "Content, AI Services", "cx_o_content"),
        N("y_gw", "ctl", 2.25, "Model Gateway", "Premium", "cx_s_gw"),
        N("y_ret", "ctl", 4, "Records and retention", "governance", "cx_a_ret"),
        N("y_cpe", "run", 1, "Content Platform Engine", "repository", "cx_a_cpe"),
        N("y_prem", "run", 2.75, "Premium agents", "redact, hold, classify", "cx_u_prem"),
        N("y_wdu", "run", 4.5, "Document Understanding", "extraction", "cx_s_wdu"),
        N("y_db", "state", 0.5, "Metadata databases", "PostgreSQL and others", "cx_d_db"),
        N("y_obj", "state", 2, "Content storage", "S3, file", "cx_d_obj"),
        N("y_idx", "state", 3.5, "Search and vectors", "OpenSearch", "cx_d_vec"),
        N("y_llm", "plat", 2.25, "Models", "through the gateway", None),
        N("y_ocp", "plat", 4, "OpenShift or Kubernetes", "ROSA HCP supported", "cx_p_ocp"),
    ], links=[
        L("y_usr", "y_nav", "browse, ask"), L("y_ag", "y_mcp", "MCP tools"), L("y_app", "y_api", "API calls"),
        L("y_nav", "y_cpe", "content requests"), L("y_mcp", "y_cpe", "search, act"), L("y_api", "y_cpe", "CRUD"),
        L("y_cpe", "y_db", "metadata"), L("y_cpe", "y_obj", "content"), L("y_cpe", "y_idx", "index", "obs"),
        L("y_prem", "y_cpe", "update content"), L("y_prem", "y_gw", "reason", "ctl"), L("y_gw", "y_llm", "inference"),
        L("y_wdu", "y_prem", "extracted fields"), L("y_ret", "y_cpe", "retention rules", "ctl"), L("y_ops", "y_cpe", "deploy", "ctl"),
        L("y_wdu", "y_ocp", "runs on"),
    ]),
    planes=[
        ("Control plane", "Operators deploy and upgrade every component; records and retention policies govern content; the Model Gateway decides which model serves AI features."),
        ("Data plane", "Navigator, the content APIs and the MCP server send requests to the Content Platform Engine; Premium agents and Document Understanding act on documents."),
        ("Stores", "Metadata in databases, content in S3 or file storage areas, and full-text and vector indexes in OpenSearch."),
    ],
    dec=[
        ("SaaS or containers?", "Content Cortex SaaS (GA 15 September 2026) for new repositories; containers on OpenShift or ROSA where content must stay on site or integrate deeply.", "SaaS removes operations; containers keep full control."),
        ("Where does content live?", "S3 storage areas with immutable buckets for records.", "Cheaper and supports retention locks."),
        ("How do agents use content?", "Through the Remote MCP Server with OAuth, respecting document permissions.", "Agents see only what the user may see."),
    ],
    topo=[
        T("Containers on OpenShift", "Customer-managed", "CPE, Navigator and AI services on OpenShift with external databases and S3.", "Hours", "Database and storage replication",
          [("Cluster", ["CPE replicas", "Navigator", "AI services"]), ("Data services", ["Databases", "S3"])], "Database HA and storage replication", src=["ccdocs"]),
        T("Content Cortex SaaS", "IBM-managed", "IBM runs the service; customers connect users, apps and agents.", "Service-managed", "Service-managed",
          [("IBM SaaS", ["Content Cortex"]), ("Customer", ["Users, apps, agents"])], "HTTPS", src=["ccsaas"]),
    ],
    ha=[
        ("Content Platform Engine", "Several replicas.", "Configuration in the CR.", "Redeploy in DR."),
        ("Databases", "Database HA.", "Backups.", "Replication."),
        ("Content storage", "Durable S3 or replicated file.", "Versioning or backups.", "Bucket replication."),
        ("Search index", "OpenSearch replicas.", "Snapshots.", "Re-index."),
    ],
    sec=[
        ("Identity and access", "LDAP or SCIM directories; document ACLs and security markings.", None),
        ("AI and agents", "External agents use OAuth 2.0 through the Remote MCP Server with the user's permissions.", "dvccmcp"),
        ("Data protection", "Redaction agents remove sensitive data permanently or by role.", "ccprem"),
        ("Audit and compliance", "Records management and legal holds with audit.", None),
        ("Network", "Routes with TLS; private access to databases and storage.", None),
    ],
    ints=[
        ("in", "Users", "Navigator, Outlook", "SSO", "Content work"),
        ("in", "Applications", "GraphQL, CMIS, Java API", "OAuth or LDAP", "Content services"),
        ("in", "AI agents", "Remote MCP Server", "OAuth 2.0", "Search and act"),
        ("out", "Models", "Model Gateway", "Provider credentials", "AI features"),
        ("out", "Storage", "S3, file", "Credentials", "Content"),
    ],
    ops=[
        ("Install", "Operators and Helm (Helm 4.0+) from the container repository."),
        ("Upgrades", "Follow releases and patches."),
        ("Monitoring", "CPE and Navigator metrics."),
        ("Capacity", "Document volumes, users and AI usage."),
    ],
)
