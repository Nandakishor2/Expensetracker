import NavItem from "./NavItem";
import { BsBank } from "react-icons/bs";
import { FaCreditCard, FaHandHoldingUsd, FaReceipt } from "react-icons/fa";
import { FaHandHoldingDollar } from "react-icons/fa6";
import { LuTrendingUp, LuWallet } from "react-icons/lu";
import { MdApps, MdDashboard } from "react-icons/md";
import { TbTransactionRupee } from "react-icons/tb";
import { Link } from "react-router-dom";

function SideNavbar() {
    return (
        <ul>
            <li>
                <Link to="/">
                    <NavItem Icon={MdDashboard} name="Dashboard" onClick={() => {}} />
                </Link>
            </li>
            <li>
                <Link to="/financial-sources">
                    <NavItem Icon={LuWallet} name="Financial Sources" onClick={() => {}} />
                </Link>
            </li>
            <li>
                <Link to="/accounts">
                    <NavItem Icon={BsBank} name="Accounts" onClick={() => {}} />
                </Link>
            </li>
            <li>
                <Link to="/credit-cards">
                    <NavItem Icon={FaCreditCard} name="Credit Cards" onClick={() => {}} />
                </Link>
            </li>
            <li>
                <Link to="/loans">
                    <NavItem Icon={FaHandHoldingDollar} name="Loans" onClick={() => {}} />
                </Link>
            </li>
            <li>
                <Link to="/applications">
                    <NavItem Icon={MdApps} name="Applications" onClick={() => {}} />
                </Link>
            </li>
            <li>
                <Link to="/transactions">
                    <NavItem Icon={TbTransactionRupee} name="Transactions" onClick={() => {}} />
                </Link>
            </li>
            <li>
                <Link to="/investments">
                    <NavItem Icon={LuTrendingUp} name="Investments" onClick={() => {}} />
                </Link>
            </li>
            <li>
                <Link to="/expenditure">
                    <NavItem Icon={FaReceipt} name="Expenditure" onClick={() => {}} />
                </Link>
            </li>
            <li>
                <Link to="/receivables">
                    <NavItem Icon={FaHandHoldingUsd} name="Receivables" onClick={() => {}} />
                </Link>
            </li>
        </ul>
    );
}

export default SideNavbar;
